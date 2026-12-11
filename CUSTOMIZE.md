# Maintaining this profile

**English** | [简体中文](CUSTOMIZE.zh-CN.md)

## Bilingual documentation

Use English in `README.md` and keep the complete Simplified Chinese version in `README.zh-CN.md`. Put language links near the top of both files. Update both versions together, including project descriptions, limitations and links.

This is also the documentation convention for my own public projects. Keep upstream attribution and license terms in both versions. Forks retain their upstream documentation and identity.

## Avatar

The README uses the avatar already set on my GitHub account. Editing this repository does not change the account avatar.

## Content and layout

The profile covers About me, Tech stack, the main long-term project and public projects, GitHub data, and Contact. Keep the current structure and compact project table. Additional projects and statistics are collapsed by default. Do not add star rankings or a long employment history.

RadarWeb is a private project. Its public description covers features and high-level design only; do not add application source, data, credentials or private deployment details.

## Editing on GitHub

Open [the English editor](https://github.com/Alervery/Alervery/edit/main/README.md) or [the Chinese editor](https://github.com/Alervery/Alervery/edit/main/README.zh-CN.md). Edit the text or project table, check Preview, then choose Commit changes to save. The English README is displayed on the profile; the language link opens the Chinese file.

## Technology labels

The labels are SVG files in this repository. Edit `tools/build_badges.py` and run it to regenerate them. They do not depend on an external statistics or badge service.

## Public-data cards

Run `python tools/update_stats.py`. The script reads public GitHub data without a token and generates the local cards and snapshot. It does not include star counts.
