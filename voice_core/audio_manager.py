"""
Audio Manager Module
====================
Handles audio device management and audio file operations
"""

import os
import wave
import pyaudio
import logging
from typing import Optional, List, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)

class AudioManager:
    """Manages audio devices and audio file operations"""
    
    def __init__(self, config: Any):
        self.config = config
        self.audio = pyaudio.PyAudio()
        self.stream: Optional[pyaudio.Stream] = None
        
    def list_audio_devices(self) -> List[Dict[str, Any]]:
        """List all available audio devices"""
        devices: List[Dict[str, Any]] = []
        for i in range(self.audio.get_device_count()):
            device_info = self.audio.get_device_info_by_index(i)
            devices.append({
                'index': i,
                'name': device_info['name'],
                'channels': device_info['maxInputChannels'],
                'sample_rate': int(device_info['defaultSampleRate'])
            })
        return devices
    
    def start_recording(self, duration: Optional[int] = None) -> bool:
        """Start recording audio from microphone"""
        try:
            self.stream = self.audio.open(
                format=pyaudio.paInt16,
                channels=self.config.channels,
                rate=self.config.sample_rate,
                input=True,
                frames_per_buffer=self.config.chunk_size
            )
            logger.info("Audio recording started")
            return True
        except Exception as e:
            logger.error(f"Failed to start recording: {e}")
            return False
    
    def stop_recording(self) -> None:
        """Stop recording and cleanup"""
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
            self.stream = None
            logger.info("Audio recording stopped")
    
    def record_audio(self, duration: int) -> bytes:
        """Record audio for specified duration"""
        if not self.start_recording():
            return b''
        
        frames: List[bytes] = []
        for _ in range(0, int(self.config.sample_rate / self.config.chunk_size * duration)):
            data = self.stream.read(self.config.chunk_size, exception_on_overflow=False)
            frames.append(data)
        
        self.stop_recording()
        return b''.join(frames)
    
    def save_audio(self, audio_data: bytes, filename: Optional[str] = None) -> str:
        """Save audio data to WAV file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"audio_{timestamp}.wav"
        
        filepath = os.path.join(self.config.audio_cache_dir, filename)
        os.makedirs(self.config.audio_cache_dir, exist_ok=True)
        
        with wave.open(filepath, 'wb') as wf:
            wf.setnchannels(self.config.channels)
            wf.setsampwidth(self.audio.get_sample_size(pyaudio.paInt16))
            wf.setframerate(self.config.sample_rate)
            wf.writeframes(audio_data)
        
        logger.info(f"Audio saved to {filepath}")
        return filepath
    
    def cleanup(self) -> None:
        """Cleanup audio resources"""
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        self.audio.terminate()
        logger.info("Audio manager cleaned up")
