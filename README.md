# bbss-agent-leadopvolg

Managed agent van BBs Solutions, gebouwd met de Mistral Agents SDK (versie 1.1.3).
De agent volgt leads uit de gratis veiligheidscheck van bbss.pro op met precies één
persoonlijke opvolgmail. Het concept wordt altijd eerst aan Ben getoond; het
versturen vereist expliciete goedkeuring.

## Wat de agent doet
- Leest leadgegevens (naam, e-mailadres, website, datum).
- Schrijft precies één nuchtere opvolgmail in het Nederlands.
- Toont het concept aan Ben en verstuurt daarna via Resend.
- Niet meer dan één mail per lead; geen verkoopdruk, geen winstbeloftes.

## Bestanden
- `main.py` — definitie van de agent, de instructies en de e-mailtool
- `pyproject.toml` — projectnaam en dependencies
- `.env.example` — voorbeeldomgeving voor lokaal gebruik
- `AGENTS.md` — vaste werkwijze voor AI-assistenten op deze repository

## Benodigdheden
- Python 3.12 of nieuwer
- uv (https://docs.astral.sh/uv/)
- Een MISTRAL_API_KEY met workflows ingeschakeld (Mistral Studio)
- De GitHub-connector gekoppeld in Mistral Studio (nodig voor de deploy)

## Secrets (Mistral Studio Secret Manager)
| Naam | Doel |
| --- | --- |
| RESEND_API_KEY | Versturen van e-mail via Resend |

De omgevingsvariabelen `RESEND_FROM` (standaard `BBs Solutions <benjamin@myfreemium.app>`)
en `REPLY_TO` (standaard `b-t-w.top@proton.me`) mogen desgewenst worden aangepast.

## Installeren en deployen
```bash
uv sync
cp .env.example .env   # vul MISTRAL_API_KEY in
uv run --env-file .env agents deploy
```

Na een geslaagde deploy is de agent zichtbaar en bruikbaar in Vibe onder Agents.
