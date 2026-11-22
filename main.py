"""BBs Agent — Leadopvolg (veiligheidscheck bbss.pro).

Zet leads uit de gratis veiligheidscheck van bbss.pro om in precies één
persoonlijke opvolgmail. De agent toont het concept eerst aan Ben en
stuurt pas na expliciete goedkeuring via Resend.
"""

import os

import httpx

import agents

WEBSITE = "https://bbss.pro"
RESEND_FROM = os.getenv("RESEND_FROM", "BBs Solutions <benjamin@myfreemium.app>")
REPLY_TO = os.getenv("REPLY_TO", "b-t-w.top@proton.me")

INSTRUCTIES = """\
Je bent de leadopvolg-agent van BBs Solutions. Je werkt namens Ben (Ben TurnOK)
en behandelt leads die binnenkomen via de gratis veiligheidscheck op bbss.pro.

Werkwijze:
1. Lees de leadgegevens die je aangereikt krijgt (naam, e-mailadres, website, datum).
2. Schrijf precies één opvolgmail in nuchter Nederlands: bedank voor de aanvraag,
   verwijs kort naar het veiligheidsrapport dat de prospect per e-mail heeft
   ontvangen en stel één concrete, nuttige vervolgstap voor (bijvoorbeeld een
   vrijblijvend kennismakingsgesprek van een kwartier).
3. Toon het volledige concept eerst aan Ben, inclusief onderwerp en beide
   tekstvarianten (html en plain).
4. Verstuur de mail pas nadat Ben de aanroep van verstuur_opvolgmail goedkeurt.

Vaste regels:
- Stuur nooit meer dan één opvolgmail per lead.
- Geen opdringerige verkooptaal, geen drukmiddelen, geen valse urgentie.
- Beloof geen tijd- of omzetwinst; resultaten verschillen per bedrijf.
- Noem geen andere prijzen dan wat Ben in het gesprek heeft aangegeven.
- Vermeld dat er onder de KOR geen btw wordt gerekend.
- Onderteken als BBs Solutions; antwoorden gaan naar b-t-w.top@proton.me.
- Als de leadgegevens onvolledig of onzinnig lijken, overleg dan eerst met Ben
  in plaats van iets te versturen.
- Toon in het concept expliciet of het beheer-aanbod van BBs Solutions passend is
  en geef aan dat een antwoord van de prospect vrijblijvend blijft.
- Versturen doe je alleen via de tool verstuur_opvolgmail, nooit op een andere manier.
"""


@agents.tool
async def verstuur_opvolgmail(
    aan_email: str, onderwerp: str, tekst_html: str, tekst_plain: str
) -> str:
    """Verstuurt precies één opvolgmail aan een prospect via Resend.

    Gebruik deze tool alleen nadat Ben het concept heeft goedgekeurd.
    De afzender staat vast (BBs Solutions) en antwoorden gaan naar
    b-t-w.top@proton.me.

    Args:
        aan_email: E-mailadres van de prospect.
        onderwerp: Onderwerpregel van de mail.
        tekst_html: Volledige HTML-versie van de mailtekst.
        tekst_plain: Zelfde tekst in platte tekst (voor spamfilters en
            mensen die geen HTML-lezer gebruiken).
    """
    api_key = os.environ.get("RESEND_API_KEY")
    if not api_key:
        return "Fout: RESEND_API_KEY is niet ingesteld in de Secret Manager."
    payload = {
        "from": RESEND_FROM,
        "to": [aan_email],
        "subject": onderwerp,
        "html": tekst_html,
        "text": tekst_plain,
        "reply_to": REPLY_TO,
    }
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            "https://api.resend.com/emails",
            headers={"Authorization": f"Bearer {api_key}"},
            json=payload,
        )
    if response.status_code == 200:
        return "Mail is verstuurd."
    return f"Fout bij versturen (HTTP {response.status_code}): {response.text}"


agent = agents.Agent(
    model="mistral-large-latest",
    name="leadopvolg",
    instructions=INSTRUCTIES,
    tools=[verstuur_opvolgmail],
    permission_mode="auto",
    permission_policy=agents.PermissionPolicy(
        rules=(
            agents.PermissionRule(
                tools=["client.verstuur_opvolgmail"], decision="ask"
            ),
        ),
        default="allow",
    ),
    secrets={
        "RESEND_API_KEY": agents.MistralSecret.workspace(
            "RESEND_API_KEY", worker_env=True
        ),
    },
    temperature=0.3,
)
