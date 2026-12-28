# customer-voice

A reusable Jupyter notebook that adapts Google Sensemaker to uncover customer needs, recurring concerns, and sentiment across customer conversations. The Uber case study applies it to 2,338 public reviews. The code is in [Conversation Pattern Discovery](https://github.com/Ghifariyadi/conversation-pattern-discovery).

**Website:** https://ghifariyadi.github.io/customer-voice/

## What is in here

| File | Purpose |
| --- | --- |
| `index.html` | What the notebook does, how it adapts Google Sensemaker, and how it works |
| `uber/index.html` | The Uber case study |
| `uber/dashboard.html` | The interactive dashboard, shown inside the case study |
| `uber/reviews.js`, `uber/results.js` | The reviews and the results of the analysis, both keyed by `participant_id` |
| `scripts/update_uber_data.py` | Turns the notebook's CSV files into the two data files above |
| `scripts/uber_subtopic_labels.json` | A short label for each subtopic the model wrote |
| `run-*.webp` | Pictures of the dashboard used in the How It Works walkthrough, with all 2,338 reviews |
| `case-study.webp`, `case-study-phone.webp` | Pictures of the current dashboard, with all 2,338 reviews |
| `dataset-page.webp`, `dataset-page-phone.webp` | Screenshots of the dataset page on Hugging Face |
| `preview.png` | The image shown when the link is shared |
| `FONT_LICENSE.txt` | License for the embedded fonts |

## Data

The reviews come from [argilla/uber-reviews](https://huggingface.co/datasets/argilla/uber-reviews), a public dataset of 2,347 English reviews from 2013 to 2019, collected from review sites such as Sitejabber and ConsumerAffairs. After removing duplicates, 2,338 remain, and the case study uses all of them.

Things to keep in mind:

- Review sites attract complaints, so the share of negative reviews says little about Uber customers in general.
- The reviews are from 2013 to 2019 and may not match Uber today.
- One review can appear under several topics. Topic and subtopic counts are different reviews, so percentages add up to more than 100%.
- Sentiment belongs to each topic mention, not to a review as a whole. There are 5,378 mentions.
- 808 mentions (15%) have no named subtopic and appear as Other: 425 after the automated check ran out of retries, 365 chosen by the model, and 18 without a list of subtopics to choose from.
- Slurs, email addresses and phone numbers are masked on the website.
- Gemini assigned the topics, subtopics and sentiment, and it can get some wrong.

The analysis is an adaptation of [Google Sensemaker](https://github.com/Jigsaw-Code/sensemaking-tools). This project is not affiliated with any company or organization mentioned.

## Update the case study

After a new run of the notebook, with both repositories next to each other:

```
python3 scripts/update_uber_data.py ../conversation-pattern-discovery
```

This rewrites `uber/reviews.js`, `uber/results.js` and every number in `uber/index.html` marked with `data-figure`. It needs only Python 3.9 or newer.

Then check three things by hand:

1. New subtopics are listed by the script and show the model's wording until they get a label in `scripts/uber_subtopic_labels.json`.
2. The wording and quotes in Key Findings, and the examples in Methodology and Analysis Output, still fit the new results.
3. The version in `results.js?v=1` and `reviews.js?v=1` goes up, so browsers do not keep the old files.

## Run it locally

Open `index.html` in a browser. There is nothing to install.
