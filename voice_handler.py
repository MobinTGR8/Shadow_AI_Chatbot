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
                if st.button("🎙️ Transcribe Audio", type="primary"):
                    return self.process_audio_file(audio_file)
            
            with col2:
                if st.button("🔍 Analyze Sentiment"):
                    return self.analyze_audio_sentiment(audio_file)
        
        return None
    
    def process_audio_file(self, audio_file):
        """Process uploaded audio file and convert to text"""
        with st.spinner("Converting speech to text..."):
            try:
                # Convert to WAV if necessary
                if audio_file.type != 'audio/wav':
                    audio_data = self.convert_to_wav(audio_file)
                else:
                    audio_data = audio_file.getvalue()
                
                # Save to temporary file
                with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                    tmp_file.write(audio_data)
                    tmp_path = tmp_file.name
                
                # Convert speech to text
                text = self.speech_to_text(tmp_path)
                
                # Clean up
                os.unlink(tmp_path)
                
                if text:
                    st.success("✅ Transcription successful!")
                    st.info(f"**Transcribed text:** {text}")
                    return text
                else:
                    st.error("❌ Could not transcribe audio. Please try again.")
                    
            except Exception as e:
                st.error(f"❌ Error processing audio: {str(e)}")
        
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
            st.warning(f"Could not convert audio format: {e}. Trying direct processing...")
            return audio_file.getvalue()
    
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
            return None
        except sr.RequestError as e:
            st.error(f"🌐 Could not request results from Google Speech Recognition service: {e}")
            return None
        except Exception as e:
            st.error(f"⚠️ Error processing audio file: {e}")
            return None
    
    def analyze_audio_sentiment(self, audio_file):
        """Analyze sentiment from audio (placeholder for advanced implementation)"""
        st.info("🎵 Audio sentiment analysis would require advanced audio processing libraries. Currently focusing on transcription.")
        return None
    
    def get_audio_duration(self, audio_file):
        """Get duration of audio file"""
        try:
            audio = AudioSegment.from_file(io.BytesIO(audio_file.getvalue()))
            return len(audio) / 1000  # Convert to seconds
        except:
            return None