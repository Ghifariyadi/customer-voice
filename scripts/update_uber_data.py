"""Turn the notebook's results into the data files of the Uber case study.

    python3 scripts/update_uber_data.py ../conversation-pattern-discovery

Reads  data/uber_reviews_full.csv, outputs/uber/sentiment_results.csv and outputs/uber/run_health.json
Writes uber/reviews.js, uber/results.js and every number in uber/index.html marked with data-figure

Topics, subtopics, sentiment and quotes are copied as the model returned them. Only three things
differ on the website: slurs, email addresses and phone numbers are masked, topic names omit the
leading "Uber", and long subtopics get a short label from scripts/uber_subtopic_labels.json.
Standard library only.
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
LABELS = SITE / 'scripts' / 'uber_subtopic_labels.json'
MOODS = ['Negative', 'Positive', 'Neutral', 'Mixed', 'Unclear']
SLURS = r'(?i)\b(fag(?:got)?s?|n[i1]gg(?:er|a)s?|ch[i1]nks?|sp[i1]cs?|k[i1]kes?|tranny|trannies|retard(?:s|ed)?|pakis?|towelheads?|ragheads?|wetbacks?|gooks?|dykes?)\b'


def mask(text):
    text = re.sub(SLURS, lambda m: m[0][0] + '*' * (len(m[0]) - 1), text)
    text = re.sub(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+', '[email]', text)
    return re.sub(r'(?<![\d$])(?:\+?\d{1,2}[-. ])?\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b', '[phone]', text).strip()


def topic_label(topic):
    return topic.removeprefix('Uber ')


def read_csv(path):
    csv.field_size_limit(10**9)
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def load(notebook):
    """Read the three source files and stop if they do not belong together."""
    notebook = Path(notebook)
    reviews = read_csv(notebook / 'data/uber_reviews_full.csv')
    rows = read_csv(notebook / 'outputs/uber/sentiment_results.csv')
    health = json.loads((notebook / 'outputs/uber/run_health.json').read_text())
    ids = {r['participant_id'] for r in reviews}
    if len(ids) != len(reviews):
        sys.exit('Some participant_id values are used twice in uber_reviews_full.csv')
    if strange := {r['participant_id'] for r in rows} - ids:
        sys.exit(f'{len(strange)} participant_id values in the results are not in uber_reviews_full.csv')
    if strange := {r['sentiment'] for r in rows} - set(MOODS):
        sys.exit(f'Unknown sentiment: {strange}')
    labels = json.loads(LABELS.read_text(encoding='utf-8'))
    for name in sorted({r['opinion'] for r in rows} - set(labels) - {'Other'}):
        print('No short label, showing the model wording:', name)
    return reviews, rows, health, labels


def write_js(path, name, value):
    text = json.dumps(value, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    path.write_text(f'window.{name}={text}\n', encoding='utf-8')


def write_data(reviews, rows, labels):
    topics = sorted({r['topic'] for r in rows})
    subs = sorted({r['opinion'] for r in rows})
    t_at, s_at = {t: i for i, t in enumerate(topics)}, {s: i for i, s in enumerate(subs)}
    mentions = {}
    for r in rows:
        mentions.setdefault(r['participant_id'], []).append(
            [t_at[r['topic']], s_at[r['opinion']], mask(r['quote']), MOODS.index(r['sentiment'])])
    write_js(SITE / 'uber/reviews.js', 'REVIEWS', [[r['participant_id'], mask(r['survey_text'])] for r in reviews])
    write_js(SITE / 'uber/results.js', 'RESULTS', {
        'topics': [[t, topic_label(t)] for t in topics],
        'subtopics': [[s, labels.get(s, s)] for s in subs],
        'sentiments': MOODS,
        'mentions': {r['participant_id']: mentions[r['participant_id']] for r in reviews if r['participant_id'] in mentions},
    })


def select(rows, labels, topic='', subtopic='', sentiment=''):
    return [r for r in rows if (not topic or topic_label(r['topic']) == topic)
            and (not subtopic or labels.get(r['opinion'], r['opinion']) == subtopic)
            and (not sentiment or r['sentiment'] == sentiment)]


def count(found):
    """Different reviews, however often each one is mentioned."""
    return len({r['participant_id'] for r in found})


def fill_figures(page, reviews, rows, health, labels):
    """Recalculate <span data-figure="reviews" data-topic="Pricing and Fares">625</span> and its kind."""
    def figure(m):
        tag, attrs, kind = m[1], m[2], m[3]
        want = dict(re.findall(r'data-(topic|subtopic|sentiment)="([^"]*)"', attrs))
        found = select(rows, labels, **want)
        if want and not found:
            sys.exit(f'Nothing matches {want}, update the finding in uber/index.html')
        value = {
            'reviews': lambda: f'{count(found):,}',
            'share': lambda: f'{count(found) / len(reviews):.0%}',
            'mentions': lambda: f'{len(found):,}',
            'mentions-share': lambda: f'{len(found) / len(rows):.0%}',
        }.get(kind, lambda: f'{health[kind]:,}')()
        return f'<{tag} {attrs}>{value}</{tag}>'
    return re.sub(r'<(\w+) ([^>]*data-figure="([^"]+)"[^>]*)>[^<]*</\1>', figure, page)


def main(notebook):
    reviews, rows, health, labels = load(notebook)
    write_data(reviews, rows, labels)
    page = SITE / 'uber/index.html'
    page.write_text(fill_figures(page.read_text(encoding='utf-8'), reviews, rows, health, labels), encoding='utf-8')
    print(f'{len(reviews):,} reviews, {count(rows):,} with results, {len(rows):,} topic mentions')
    print('Sentiment:', dict(Counter(r['sentiment'] for r in rows).most_common()))
    print('Without a named subtopic:', sum(r['opinion'] == 'Other' for r in rows))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
