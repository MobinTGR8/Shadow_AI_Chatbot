import streamlit as st
import speech_recognition as sr
import tempfile
import os

class VoiceHandler:
    def __init__(self):
        self.recognizer = sr.Recognizer()
    
    def handle_audio_upload(self):
        """Handle audio file upload and convert to text"""
        st.subheader("🎤 Voice Input")
        
        # File uploader for audio files
        audio_file = st.file_uploader(
            "Upload an audio file", 
            type=['wav', 'mp3', 'm4a', 'ogg'],
            help="Supported formats: WAV, MP3, M4A, OGG"
        )
        
        if audio_file is not None:
            # Display audio player
            st.audio(audio_file, format=f"audio/{audio_file.type.split('/')[-1]}")
            
            if st.button("Transcribe Audio"):
                with st.spinner("Converting speech to text..."):
                    try:
                        # Save uploaded file temporarily
                        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                            tmp_file.write(audio_file.getvalue())
                            tmp_path = tmp_file.name
                        
                        # Convert speech to text
                        text = self.speech_to_text(tmp_path)
                        
                        # Clean up
                        os.unlink(tmp_path)
                        
                        if text:
                            st.success("Transcription successful!")
                            return text
                        else:
                            st.error("Could not transcribe audio. Please try again.")
                            
                    except Exception as e:
                        st.error(f"Error processing audio: {e}")
                        return None
        
        return None
    
    def speech_to_text(self, audio_file_path):
        """Convert speech to text from audio file"""
        try:
            with sr.AudioFile(audio_file_path) as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                # Listen to the audio file
                audio_data = self.recognizer.record(source)
                # Convert speech to text
                text = self.recognizer.recognize_google(audio_data)
                return text
                
        except sr.UnknownValueError:
            st.error("Google Speech Recognition could not understand the audio")
            return None
        except sr.RequestError as e:
            st.error(f"Could not request results from Google Speech Recognition service; {e}")
            return None
        except Exception as e:
            st.error(f"Error processing audio file: {e}")
            return None
    
    def get_voice_input_ui(self):
        """Return the voice input UI component"""
        return self.handle_audio_upload()