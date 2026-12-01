# Survey methodology

## Who is included

The starting point is people who live in France and chose “I create code as a primary part of my job” in `CodeMain`. The app uses country of residence and that answer to identify the default group. It leaves employment status unrestricted.

The 2026 file has 30,903 responses. Of those, 794 respondents live in France and 628 meet the coding criterion. The IT services checkbox leaves 90 respondents who also chose “IT services, consulting, systems integration, or managed services” for their industry. Role, company size and work experience filters further narrow the selection. Work experience comes from `WorkExp`, with missing or unparseable values grouped under Unknown.

## How percentages are calculated

Each chart divides by the number of people in the selected group who answered that field. Blank responses are excluded. Explicit answers such as “Not sure” and “Not applicable” stay in the count. For questions with multiple answers, each person counts once per selected option. The percentages can add up to more than 100%.

Some questions have separate columns for different parts of the same question. For example, `AIWorkCurrentlyUse` has a value only when someone selects at least one current task. Its percentages describe those respondents. A blank can mean the respondent skipped the question, did not see it or left that part empty. Each column has its own denominator.

Comparisons use the number of people who answered within each group. By default, groups need at least 10 answers to appear. The chart shows at most 12 entries and the detailed tables include every eligible row.

## Dashboard metrics

| Card | Counted answers | Base |
| --- | --- | --- |
| Use coding assistants | Selected “AI coding assistants or coding agents” | Respondents who answered `AISelect` |
| Report conditional trust | Trust easily verifiable output, low-risk tasks only, or many tasks except important work decisions | Respondents who answered `AITrust` |
| Learned AI at work | Learned at work only or both at work and independently | Respondents who answered `LearnAI` |

A few respondents selected both an AI-use category and non-use in `AISelect`. The app keeps the original responses and counts explicit selections. The dashboard gives the number of conflicting answers.

## Limits

This was a voluntary online survey. The percentages describe the people who answered and can differ from rates in the general developer population or at a specific employer. Use the results to choose what to try in a pilot. Productivity, defects and costs need to be measured during the pilot itself.

The project uses 2026 data. Comparing responses with 2025 would require checking wording, who saw each question and which options can be matched across years.

Sources: [survey archive](https://github.com/StackExchange/Survey/tree/main/packages/archive/2026), [questionnaire](https://github.com/StackExchange/Survey/tree/releases/2026/questions), and [official results](https://survey.stackoverflow.co/2026).
