# model-retirement-alert

[![model-retirements](https://github.com/changedon/model-retirement-alert/actions/workflows/model-retirements.yml/badge.svg)](https://github.com/changedon/model-retirement-alert/actions/workflows/model-retirements.yml)

OpenAI, Anthropic and Google retire models on dates they publish, and sometimes move. A call to a retired model fails. This repository opens an issue when one of the three retirement lists changes. [See one](https://github.com/changedon/model-retirement-alert/issues?q=is%3Aissue).

[![Use this template](https://img.shields.io/badge/Use_this_template-1f883d)](https://github.com/changedon/model-retirement-alert/generate)

## Set up

1. Click **Use this template**, then **Create a new repository**.
2. In `.github/workflows/model-retirements.yml`, keep the lists of the providers you call.
3. In the **Actions** tab, run `model-retirements` once by hand. It looks 7 days back.

The schedule then runs every day at 09:40 UTC. GitHub pauses scheduled workflows after 60 days without activity in a public repository.

## The dates already published

```sh
npx -y changedon list_scheduled_changes topic=ai-models
```

The lists: [OpenAI](https://changedon.com/ia-retraits-modeles-openai/), [Claude](https://changedon.com/ia-retraits-modeles-claude/), [Gemini on Google Cloud](https://changedon.com/ia-google-cloud-retraits/).

## Source

The data comes from [changedon.com](https://changedon.com), which keeps every version of public registers and dates each change. Its calls need no API key and are limited to 1,000 per hour per IP address. The issue is opened by the [ChangedOn register watch](https://github.com/marketplace/actions/changedon-register-watch) action. Client, API description and other recipes: [changedon/changedon](https://github.com/changedon/changedon).

MIT licence.
