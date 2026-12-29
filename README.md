# model-retirement-alert

[![model-retirements](https://github.com/changedon/model-retirement-alert/actions/workflows/model-retirements.yml/badge.svg)](https://github.com/changedon/model-retirement-alert/actions/workflows/model-retirements.yml)

OpenAI, Anthropic and Google retire models on dates they publish, and sometimes move. A call to a retired model fails. This workflow reads the code of its repository and opens one issue for each model it calls that is retired or will be within 180 days, with the file, the line and the replacement. [See one](https://github.com/changedon/model-retirement-alert/issues?q=is%3Aissue%20gpt-4o).

It does the same for the Node.js, Python, Docker base image and AWS Lambda versions the repository declares.

[![Use this template](https://img.shields.io/badge/Use_this_template-1f883d)](https://github.com/changedon/model-retirement-alert/generate)

## Set up

In a repository you already have, copy `.github/workflows/model-retirements.yml`, then run `model-retirements` once by hand in the **Actions** tab.

For a new repository, click **Use this template** and replace the `example` folder with your code.

The schedule then runs every day at 09:40 UTC. An issue is never opened twice. GitHub pauses scheduled workflows after 60 days without activity in a public repository.

What the action reads and what it leaves aside: [GitHub action](https://github.com/changedon/changedon/blob/main/docs/action.md).

## The dates already published

```sh
npx -y changedon list_scheduled_changes topic=ai-models
```

The lists: [OpenAI](https://changedon.com/ia-retraits-modeles-openai/), [Claude](https://changedon.com/ia-retraits-modeles-claude/), [Gemini on Google Cloud](https://changedon.com/ia-google-cloud-retraits/).

## Source

The dates come from [changedon.com](https://changedon.com), which keeps every version of public registers and dates each change. Its calls need no API key and are limited to 1,000 per hour per IP address. The issue is opened by the [ChangedOn register watch](https://github.com/marketplace/actions/changedon-register-watch) action. Client, API description and other recipes: [changedon/changedon](https://github.com/changedon/changedon).

MIT licence.
