# customer-voice

Find out why customers behave the way they do. A walk through the notebook, with a separate case study of 100 public Uber reviews, made with [Conversation Pattern Discovery](https://github.com/Ghifariyadi/conversation-pattern-discovery).

**Website:** https://ghifariyadi.github.io/customer-voice/

## What is in here

| File | Purpose |
| --- | --- |
| `index.html` | What the notebook does, what changed from Sensemaking and how to run it |
| `uber/index.html` | The Uber case study, including the interactive dashboard and its data |
| `dashboard.webp`, `dashboard-1.webp` to `dashboard-3.webp` | Pictures of the dashboard on the main page |
| `dataset-page.webp`, `dataset-page-phone.webp` | Screenshots of the dataset page on Hugging Face |
| `preview.png` | The image shown when the link is shared |
| `FONT_LICENSE.txt` | License for the embedded fonts |

## Data

The reviews come from [argilla/uber-reviews](https://huggingface.co/datasets/argilla/uber-reviews), a public dataset of 2,347 English reviews from 2013 to 2019, collected from review sites such as Sitejabber and ConsumerAffairs. This case study uses the first 100.

Things to keep in mind:

- Review sites attract complaints, so 90% negative says little about Uber customers in general.
- The reviews are from 2013 to 2019 and may not match Uber today.
- The first 100 reviews are a small sample, not a random one.
- Gemini assigned the topics, subtopics and sentiment, and it can get some wrong.

The analysis is an adaptation of [Google Jigsaw's Sensemaking](https://github.com/Jigsaw-Code/sensemaking-tools). This project is not affiliated with Uber.

## Run it locally

Open `index.html` in a browser. There is nothing to install.
