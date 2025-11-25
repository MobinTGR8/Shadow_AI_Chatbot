import streamlit as st
import speech_recognition as sr
import tempfile
import os
from pydub import AudioSegment
import io

class VoiceHandler:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.supported_formats = ['wav', 'mp3', 'm4a', 'ogg', 'flac']
    
    def handle_audio_upload(self):
        """Handle audio file upload and convert to text"""
        st.subheader("🎤 Voice Input")
        
        with st.expander("ℹ️ How to use voice input", expanded=False):
            st.info("""
            **Instructions:**
            1. Upload an audio file (WAV, MP3, M4A, OGG, FLAC)
            2. Click 'Transcribe Audio' to convert speech to text
            3. The transcribed text will be sent to the chatbot
            
            **Supported formats:** WAV, MP3, M4A, OGG, FLAC
            **Max file size:** 10MB
            """)
        
        # File uploader for audio files
        audio_file = st.file_uploader(
            "Upload an audio file", 
            type=self.supported_formats,
            help=f"Supported formats: {', '.join(self.supported_formats).upper()}"
        )
        
        if audio_file is not None:
            # Display audio player
            st.audio(audio_file, format=f"audio/{audio_file.type.split('/')[-1]}")
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                if st.button("🎙️ Transcribe Audio", type="primary", use_container_width=True):
                    result = self.process_audio_file(audio_file)
                    if result:
                        return result
            
            with col2:
                if st.button("🔍 Analyze Sentiment", use_container_width=True):
                    st.info("🎵 Audio sentiment analysis feature coming soon!")
                    return None
        
        return None
    
    def process_audio_file(self, audio_file):
        """Process uploaded audio file and convert to text"""
        with st.spinner("🎤 Converting speech to text..."):
            try:
                # Validate file size
                if audio_file.size > 10 * 1024 * 1024:  # 10MB
                    st.error("❌ File too large. Please upload a file smaller than 10MB.")
                    return None
                
                # Convert to WAV if necessary
                if audio_file.type != 'audio/wav':
                    audio_data = self.convert_to_wav(audio_file)
                    if audio_data is None:
                        st.warning("⚠️ Trying direct processing without conversion...")
                        audio_data = audio_file.getvalue()
                else:
                    audio_data = audio_file.getvalue()
                
                # Save to temporary file
                with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                    tmp_file.write(audio_data)
                    tmp_path = tmp_file.name
                
                # Convert speech to text
                text = self.speech_to_text(tmp_path)
                
                # Clean up
                try:
                    os.unlink(tmp_path)
                except OSError as e:
                    st.warning(f"⚠️ Could not clean up temporary file: {e}")
                
                if text:
                    st.success("✅ Transcription successful!")
                    st.info(f"**Transcribed text:** {text}")
                    return text
                else:
                    st.error("❌ Could not transcribe audio. Please try again with a clearer recording.")
                    
            except Exception as e:
                st.error(f"❌ Error processing audio: {str(e)}")
                st.info("💡 Try using a different audio file or check the file format.")
        
        return None
    
    def convert_to_wav(self, audio_file):
        """Convert audio file to WAV format"""
        try:
            # Load audio file
            audio = AudioSegment.from_file(io.BytesIO(audio_file.getvalue()), 
                                         format=audio_file.type.split('/')[-1])
            # Convert to WAV
            wav_io = io.BytesIO()
            audio.export(wav_io, format="wav")
            return wav_io.getvalue()
        except Exception as e:
            st.warning(f"⚠️ Could not convert audio format: {e}")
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
            st.error("🔇 Google Speech Recognition could not understand the audio")
            st.info("💡 Try speaking more clearly or reducing background noise.")
            return None
        except sr.RequestError as e:
            st.error(f"🌐 Could not request results from Google Speech Recognition service: {e}")
            st.info("💡 Check your internet connection and try again.")
            return None
        except Exception as e:
            st.error(f"⚠️ Error processing audio file: {e}")
            return None
    
    def get_audio_duration(self, audio_file):
        """Get duration of audio file"""
        try:
            audio = AudioSegment.from_file(io.BytesIO(audio_file.getvalue()))
            return len(audio) / 1000  # Convert to seconds
        except Exception as e:
            st.warning(f"⚠️ Could not get audio duration: {e}")
            return None