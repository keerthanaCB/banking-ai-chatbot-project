from llm.voice_llm import (

    voice_llm,

    VOICE_KEYWORDS
)

from services.voice_service import (

    speech_to_text
)

from utils.logger import log_message


# =====================================================
# GOOGLE TRANSLATOR
# =====================================================

from googletrans import Translator

translator = Translator()


# =====================================================
# PROCESS VOICE
# =====================================================

def process_voice(audio_path: str):

    try:

        # =================================================
        # SPEECH TO TEXT
        # =================================================

        text = speech_to_text(audio_path)


        # =================================================
        # DETECT LANGUAGE
        # =================================================

        detected_language = (

            translator
            .detect(text)
            .lang
        )


        # =================================================
        # TRANSLATE TO ENGLISH
        # =================================================

        translated_text = (

            translator
            .translate(

                text,

                dest="en"
            )
            .text
        )


        # =================================================
        # MATCH KEYWORDS
        # =================================================

        matched_keywords = []


        for keyword in VOICE_KEYWORDS:

            if keyword.lower() in translated_text.lower():

                matched_keywords.append(keyword)


        # =================================================
        # LLM RESPONSE
        # =================================================

        response = voice_llm(translated_text)


        # =================================================
        # TRANSLATE RESPONSE BACK
        # =================================================

        translated_response = (

            translator
            .translate(

                response,

                dest=detected_language
            )
            .text
        )


        # =================================================
        # LOGGING
        # =================================================

        log_message(

            "logs/voice_logs.json",

            f"""

VOICE_AGENT

Audio:
{audio_path}

Detected Language:
{detected_language}

Original Text:
{text}

Translated Text:
{translated_text}

Response:
{translated_response}

            """
        )


        # =================================================
        # RETURN
        # =================================================

        return {

            "agent":

            "voice_agent",


            "detected_language":

            detected_language,


            "original_text":

            text,


            "translated_text":

            translated_text,


            "matched_keywords":

            matched_keywords,


            "response":

            translated_response
        }


    except Exception as e:

        return {

            "agent":

            "voice_agent",


            "error":

            str(e)
        }