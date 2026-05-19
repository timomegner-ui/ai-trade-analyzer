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
    "Die AI analysiert Marktstruktur, EMA, Long/Short, CRV, Liquidity, "
    "Smart Money und die Wahrscheinlichkeit deines Setups."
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
    [
        "1m",
        "5m",
        "15m",
        "1h",
        "4h",
        "1D"
    ]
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
    [
        "Konservativ",
        "Normal",
        "Aggressiv"
    ]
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

        # IMAGE KONVERTIEREN
        image_bytes = uploaded_file.getvalue()

        base64_image = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        mime_type = uploaded_file.type

        # AI PROMPT
        prompt = f"""
Du bist ein professioneller institutioneller
Price-Action-, Smart-Money-, EMA- und Risk-Reward-Trading-Analyst.

Analysiere das hochgeladene Chart-Bild visuell.

Asset: {symbol}
Timeframe: {timeframe}
Trading Stil: {strategy}
Risiko-Level: {risk}

Deine Hauptaufgaben:

1. Erkenne, ob bereits eine LONG-
oder SHORT-Position eingezeichnet ist.

2. Analysiere:
- Marktstruktur
- Trendrichtung
- Momentum
- EMA Struktur
- EMA 20
- EMA 50
- EMA 200
- EMA Crosses
- EMA Alignment
- EMA als dynamischer Support oder Resistance
- Liquidity
- Smart Money
- BOS
- CHOCH
- Retests
- CRV
- Wahrscheinlichkeit
- FVG
- Order Blocks
- Buy Side Liquidity
- Sell Side Liquidity

3. Wenn ein Trade eingezeichnet ist:
- Analysiere Entry
- Analysiere Stop Loss
- Analysiere Take Profit
- Schätze Trader-CRV
- Berechne realistisches AI-CRV
- Vergleiche beides

4. Wenn kein Trade sichtbar ist:
- Erstelle selbst ein realistisches Setup

EMA Regeln:

- EMA 20 zeigt kurzfristiges Momentum.
- EMA 50 zeigt mittleren Trend.
- EMA 200 zeigt übergeordneten Trend.
- Preis über EMA 20, EMA 50 und EMA 200 = bullischer Bias.
- Preis unter EMA 20, EMA 50 und EMA 200 = bärischer Bias.
- EMA 20 über EMA 50 = kurzfristig bullisch.
- EMA 20 unter EMA 50 = kurzfristig bärisch.
- EMA 50 über EMA 200 = übergeordnet bullisch.
- EMA 50 unter EMA 200 = übergeordnet bärisch.
- EMAs können als dynamischer Support oder Resistance wirken.
- Wenn EMAs nicht sichtbar sind:
  -> sage klar, dass keine EMA Analyse möglich ist.
- Nutze EMA niemals alleine als Signal.
- Kombiniere EMA immer mit Marktstruktur, BOS, Retest, Liquidity und CRV.

Trading Regeln:

- LONG wahrscheinlicher wenn:
  - letztes Hoch gebrochen wird
  - bullischer BOS sichtbar
  - bullischer Retest sichtbar
  - Momentum steigt
  - Preis über relevanten EMAs liegt
  - EMA Alignment bullisch ist

- SHORT wahrscheinlicher wenn:
  - letztes Tief gebrochen wird
  - bearisher BOS sichtbar
  - bearisher Retest sichtbar
  - Momentum fällt
  - Preis unter relevanten EMAs liegt
  - EMA Alignment bärisch ist

- Wenn Markt Range zeigt:
  -> erwähne Seitwärtsphase.

- Wenn Trade gegen HTF Trend oder EMA 200 läuft:
  -> Wahrscheinlichkeit reduzieren.

CRV Regeln:

- Unter 1:1 = schwach
- 1:1 bis 1:1.5 = mittel
- 1:2 = gut
- 1:3 = sehr gut
- Über 1:3 nur wenn realistisch

Wahrscheinlichkeits Regeln:

- Keine Garantien
- Keine 99%
- Nutze realistische Bereiche:
  - 45-55%
  - 50-60%
  - 55-65%
  - 60-70%
  - 65-75%

Wichtig:

- Keine Finanzberatung
- Schreibe wie ein echter Trader
- Kurz, direkt und professionell
- Schreibe auf Deutsch
- Wenn Preise unklar sind:
  -> nutze ungefähre Zonen

Gib die Antwort exakt so aus:

## Erkannte Position
LONG / SHORT / Keine Position erkannt

## Ergebnis
LONG / SHORT / KEIN TRADE

## Wahrscheinlichkeit
LONG Wahrscheinlichkeit: ...%
SHORT Wahrscheinlichkeit: ...%

## Warum diese Wahrscheinlichkeit?
...

## Overall Trade Score
Gesamtscore von 1-10

## Ampelsystem
🟢 Starkes Setup
🟡 Mittleres Setup
🔴 Riskantes Setup

## Einzelne Scores
Entry Score: .../10
Momentum Score: .../10
Structure Score: .../10
EMA Score: .../10
Liquidity Score: .../10
CRV Score: .../10

## Marktstruktur
Bullisch / Bärisch / Seitwärts

## EMA Analyse
EMA Trend:
EMA Alignment:
Preis relativ zu EMA 20:
Preis relativ zu EMA 50:
Preis relativ zu EMA 200:
EMA Cross:
EMA Support / Resistance:
EMA Bewertung:

## Setup Qualität
1-10

## Confidence
1-10

## Liquidity & Smart Money Analyse
Liquidity Sweep:
Liquidity Grab:
Buy Side Liquidity:
Sell Side Liquidity:
Fair Value Gap (FVG):
Order Block:
Retest Qualität:

## CRV Analyse

Dieser Abschnitt MUSS immer ausgefüllt werden.

Trader CRV:
- Schätze das sichtbare CRV des eingezeichneten Trades.
- Falls kein Trade sichtbar ist:
  Nicht erkennbar.

AI Realistisches CRV:
- Berechne realistisches CRV basierend auf:
  - Momentum
  - Struktur
  - EMA
  - Resistance
  - Support
  - Trendstärke
  - Volatilität

CRV Vergleich:
- Sage ob das Trader CRV realistisch ist
- Sage ob TP zu weit entfernt ist
- Sage ob eher kleinerer oder größerer Move realistisch ist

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
Kurze professionelle Einschätzung in 1-2 Sätzen.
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
