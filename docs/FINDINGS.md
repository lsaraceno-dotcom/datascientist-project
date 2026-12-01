# Findings from the French respondents

The default group has 628 volunteers living in France who say writing code is a primary part of their job. These figures come from the 2026 Stack Overflow Developer Survey. The base changes from row to row because each figure uses answers to a particular question or field.

| Answer | Selected | Answered | Share |
| --- | ---: | ---: | ---: |
| Uses a coding assistant or coding agent at work | 306 | 510 | 60.0% |
| Reports one of the three forms of conditional trust | 307 | 388 | 79.1% |
| Learned AI at work, possibly alongside independent learning | 347 | 628 | 55.3% |
| Uses AI to generate code in a familiar area | 227 | 303 | 74.9% |
| Uses AI to write or improve tests | 203 | 303 | 67.0% |
| Runs AI-generated output locally before using it | 273 | 355 | 76.9% |
| Checks tests or security implications first | 190 | 355 | 53.5% |

The task figures use respondents who chose at least one current AI task. The [methodology](METHODOLOGY.md) lists the three answers included under conditional trust. The optional IT services view starts with 90 respondents, so its counts are smaller still.

For HexaDev, I would start with familiar code changes and test writing. Set aside time for developers to learn the tool, run the code locally, and have someone else review the change. Track completion time, review effort and defects during the pilot.

Reproduce the counts with the [exploration script](../scripts/explore.py). File checksums are in the [data snapshot](DATA_SNAPSHOT.json).
