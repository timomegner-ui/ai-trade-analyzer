import os
import base64
from dotenv import load_dotenv
import streamlit as st
from openai import OpenAI

# API KEY LADEN
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# STREAMLIT CONFIG
st.set_page_config(
    page_title="AI Trade Analyzer",
    page_icon="📈",
    layout="centered"
)

# HEADER
st.title("📈 AI Trade Analyzer")
st.write(
    "Lade ein Chart-Bild hoch. "
    "Die AI analysiert Marktstruktur, Long/Short, CRV und Wahrscheinlichkeit."
)

# FILE UPLOAD
uploaded_file = st.file_uploader(
    "Chart hochladen",
    type=["png", "jpg", "jpeg", "webp"]
)

# INPUTS
symbol = st.text_input(
    "Asset / Coin / Aktie",
    placeholder="z.B. BTCUSDT, NAS100, EURUSD"
)

timeframe = st.selectbox(
    "Timeframe",
    ["1m", "5m", "15m", "1h", "4h", "1D"]
)

strategy = st.selectbox(
    "Trading Stil",
    [
        "Scalping",
        "Daytrading",
        "Swing Trading",
        "Breakout Trading",
        "Trendfolge",
        "Smart Money"
    ]
)

risk = st.selectbox(
    "Risiko-Level",
    ["Konservativ", "Normal", "Aggressiv"]
)

# IMAGE PREVIEW
if uploaded_file:
    st.image(
        uploaded_file,
        caption="Hochgeladenes Chart",
        use_container_width=True
    )

# BUTTON
if st.button("Trade analysieren"):

    if not uploaded_file:
        st.warning("Bitte zuerst ein Chart hochladen.")

    else:
        # BILD KONVERTIEREN
        image_bytes = uploaded_file.getvalue()

        base64_image = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        mime_type = uploaded_file.type

        # AI PROMPT
        prompt = f"""
Du bist ein professioneller Price-Action-, Smart-Money- und Risk-Reward-Trading-Analyst.

Analysiere das hochgeladene Chart-Bild visuell.

Asset: {symbol}
Timeframe: {timeframe}
Trading Stil: {strategy}
Risiko-Level: {risk}

Deine Hauptaufgaben:

1. Erkenne, ob im Chart bereits eine LONG- oder SHORT-Position eingezeichnet ist.
   Typisch sichtbar durch grüne Take-Profit-Zone und rote Stop-Loss-Zone.

2. Wenn eine Position eingezeichnet ist:
   - Erkenne, ob es LONG oder SHORT ist.
   - Analysiere den vorhandenen Trade-Plan.
   - Bewerte Entry, Stop Loss und Take Profit.
   - Prüfe, ob der Entry logisch an Support, Resistance, Retest, BOS oder CHOCH liegt.
   - Prüfe, ob der Stop Loss logisch hinter einem Hoch/Tief oder einer Zone liegt.
   - Prüfe, ob der Take Profit realistisch erreichbar ist.
   - Schätze das eingezeichnete Trader-CRV.
   - Berechne zusätzlich ein realistisches AI-CRV.
   - Vergleiche Trader-CRV und realistisches AI-CRV.
   - Sage klar, ob der Take Profit zu optimistisch, realistisch oder zu niedrig ist.
   - Gib eine realistische Wahrscheinlichkeit als Bereich aus.

3. Wenn keine Position eingezeichnet ist:
   - Erstelle selbst eine mögliche LONG- oder SHORT-Idee.
   - Berechne dafür ein realistisches AI-CRV.
   - Gib Entry, Stop Loss und Take Profit als ungefähre Zonen an.

CRV-Regeln:

- CRV bedeutet Chancen-Risiko-Verhältnis.
- Formel:
  CRV = möglicher Gewinn / mögliches Risiko.
- Beispiel:
  Risiko 20 Punkte, Gewinn 40 Punkte = CRV 1:2.
- Wenn Entry, Stop Loss und Take Profit sichtbar sind:
  -> schätze das Trader-CRV aus dem Bild.
- Wenn kein eingezeichneter Trade sichtbar ist:
  -> berechne ein AI-CRV für deine eigene Trade-Idee.
- Wenn der eingezeichnete TP weit entfernt liegt, aber vorher starke Widerstände oder Supports liegen:
  -> sage, dass das realistische CRV niedriger ist.
- Wenn Momentum und Struktur stark sind:
  -> darf das AI-CRV höher sein.
- Gute CRV-Zonen:
  -> unter 1:1 = schwach
  -> 1:1 bis 1:1.5 = mittel
  -> 1:2 oder besser = gut
  -> 1:3 oder besser = sehr gut, aber nur wenn realistisch erreichbar

Trading Logik:

- Analysiere Marktstruktur und Trendrichtung.
- Erkenne:
  - Higher Highs
  - Lower Lows
  - Break of Structure / BOS
  - Change of Character / CHOCH
  - Breakouts
  - Retests
  - Liquidity Sweeps
  - Trendlinien
  - Momentum
  - Support & Resistance
  - Kerzenstruktur

- LONG ist wahrscheinlicher, wenn das letzte Hoch gebrochen wird.
- SHORT ist wahrscheinlicher, wenn das letzte Tief gebrochen wird.
- Wenn das letzte Tief gebrochen wird:
  -> bearishes Signal / möglicher SHORT.
- Wenn das letzte Hoch gebrochen wird:
  -> bullishes Signal / möglicher LONG.
- Wenn ein Retest sichtbar ist:
  -> erwähne möglichen Entry.
- Wenn Momentum stark ist:
  -> erhöhe Confidence.
- Wenn Markt seitwärts läuft:
  -> erwähne Range.
- Wenn der Trade gegen den übergeordneten Trend läuft:
  -> senke die Wahrscheinlichkeit.
- Nutze KEIN TRADE nur, wenn das Bild wirklich unklar ist.

Wahrscheinlichkeits-Regeln:

- Gib niemals sichere Garantien.
- Nutze realistische Bereiche:
  45-55%, 50-60%, 55-65%, 60-70%, 65-75%.
- 80% oder höher nur bei extrem klarer Struktur.
- 99% niemals verwenden.
- Wenn das Setup riskant ist, aber möglich:
  -> sage z.B. 50-60%.
- Wenn Setup gut ist:
  -> sage z.B. 60-70%.
- Wenn Setup sehr sauber ist:
  -> sage z.B. 65-75%.

Wichtige Hinweise:

- Keine Finanzberatung.
- Keine Garantie.
- Schreibe wie ein echter Trader.
- Kurz, direkt und professionell.
- Schreibe auf Deutsch.
- Wenn Preiswerte nicht exakt lesbar sind, nutze ungefähre Zonen.
- Erfinde keine exakten Preise, wenn sie nicht sichtbar sind.

Gib die Antwort exakt so aus:

## Erkannte Position
LONG / SHORT / Keine Position erkannt

## Ergebnis
LONG / SHORT / KEIN TRADE

## Bewertung deines Trade-Plans
Sehr gut / Gut / Mittel / Schwach

## Wahrscheinlichkeit
...

## Warum diese Wahrscheinlichkeit?
...

## Marktstruktur
Bullisch / Bärisch / Seitwärts

## Setup Qualität
1-10

## Confidence
1-10

## CRV Analyse

Dieser Abschnitt MUSS immer ausgefüllt werden.

Trader CRV:
- Schätze das sichtbare CRV des eingezeichneten Trades.
- Falls kein Trade sichtbar ist: Nicht erkennbar.

AI Realistisches CRV:
- Berechne ein realistisches CRV basierend auf Momentum, Marktstruktur, Resistance, Support, Volatilität und Trendstärke.

CRV Vergleich:
- Sage klar, ob das Trader-CRV realistisch ist.
- Sage klar, ob der TP zu weit entfernt ist.
- Sage klar, ob eher ein kleinerer oder größerer Move realistisch ist.

Bewertung:
Schwach / Mittel / Gut / Sehr gut

Erklärung:
Kurze Erklärung warum.

## Entry Bewertung
...

## Stop Loss Bewertung
...

## Take Profit Bewertung
...

## Wichtige Trigger
LONG gültig wenn:
SHORT gültig wenn:
Setup ungültig wenn:

## Chart Analyse
Trend:
Momentum:
Letztes Hoch:
Letztes Tief:
BOS:
CHOCH:
Liquidity:
Retest:
Support:
Resistance:

## Trade Idee
Entry:
Stop Loss:
Take Profit 1:
Take Profit 2:
Ungültig wenn:

## Verbesserung
...

## Risiko
Niedrig / Mittel / Hoch

## Fazit
Kurze klare Einschätzung in 1-2 Sätzen.
"""

        # OPENAI REQUEST
        with st.spinner("Chart wird analysiert..."):

            response = client.responses.create(
                model="gpt-4.1-mini",
                input=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "input_text",
                                "text": prompt
                            },
                            {
                                "type": "input_image",
                                "image_url": f"data:{mime_type};base64,{base64_image}"
                            }
                        ]
                    }
                ]
            )

        # OUTPUT
        result = response.output_text

        st.success("Analyse abgeschlossen")

        st.subheader("Ergebnis")
        st.markdown(result)

        # DOWNLOAD BUTTON
        st.download_button(
            label="Analyse herunterladen",
            data=result,
            file_name="trade_analyse.txt",
            mime="text/plain"
        )

        #streamlit run app.py
