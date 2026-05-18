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
    "Die AI analysiert Marktstruktur, Trend und mögliche LONG/SHORT Setups."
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

        # BILD KONVERTIEREN
        image_bytes = uploaded_file.getvalue()

        base64_image = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        mime_type = uploaded_file.type

        # AI PROMPT
        prompt = f"""
        Du bist ein professioneller Price-Action-
        und Smart-Money-Trading-Analyst.

        Analysiere das hochgeladene Chart-Bild visuell.

        Asset: {symbol}
        Timeframe: {timeframe}
        Trading Stil: {strategy}
        Risiko-Level: {risk}

        Wichtige Regeln:

        - Analysiere Marktstruktur und Trendrichtung
        - Erkenne:
          - Higher Highs
          - Lower Lows
          - Break of Structure (BOS)
          - Change of Character (CHOCH)
          - Breakouts
          - Retests
          - Liquidity Sweeps
          - Trendlinien
          - Momentum
          - Support & Resistance
          - Kerzenstruktur

        Trading Logik:

        - Wenn das letzte Tief gebrochen wird:
          -> bearishes Signal / möglicher SHORT

        - Wenn das letzte Hoch gebrochen wird:
          -> bullishes Signal / möglicher LONG

        - Wenn ein Retest sichtbar ist:
          -> erwähne möglichen Entry

        - Wenn Momentum stark ist:
          -> erhöhe Confidence

        - Wenn Markt seitwärts läuft:
          -> erwähne Range

        - Nutze KEIN TRADE nur,
          wenn das Bild wirklich unklar ist.

        Wichtige Hinweise:

        - Keine Finanzberatung
        - Keine Garantie
        - Schreibe wie ein echter Trader
        - Kurz, direkt und professionell
        - Schreibe auf Deutsch

        Gib die Antwort exakt so aus:

        ## Ergebnis
        LONG / SHORT / KEIN TRADE

        ## Marktstruktur
        Bullisch / Bärisch / Seitwärts

        ## Setup Qualität
        1-10

        ## Confidence
        1-10

        ## Wichtige Trigger
        LONG wenn:
        SHORT wenn:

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

        ## Risiko
        Niedrig / Mittel / Hoch

        ## Fazit
        Kurze professionelle Trading-Zusammenfassung.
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