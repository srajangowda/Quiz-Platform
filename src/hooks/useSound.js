import { useState, useCallback, useEffect } from 'react';

// Central state for mute to share across components
let globalMuted = false;
const listeners = new Set();

const setGlobalMuted = (muted) => {
  globalMuted = muted;
  listeners.forEach(l => l(muted));
};

export const useSound = () => {
  const [isMuted, setIsMuted] = useState(globalMuted);

  useEffect(() => {
    const handleMuteChange = (muted) => setIsMuted(muted);
    listeners.add(handleMuteChange);
    return () => {
      listeners.delete(handleMuteChange);
    };
  }, []);

  const toggleMute = useCallback(() => {
    setGlobalMuted(!globalMuted);
  }, []);

  const playSound = useCallback((type) => {
    if (globalMuted) return;

    try {
      const AudioContext = window.AudioContext || window.webkitAudioContext;
      if (!AudioContext) return;

      const ctx = new AudioContext();
      const now = ctx.currentTime;

      if (type === 'click') {
        // High-pass crisp click
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.connect(gain);
        gain.connect(ctx.destination);

        osc.frequency.setValueAtTime(1500, now);
        osc.frequency.exponentialRampToValueAtTime(100, now + 0.05);

        gain.gain.setValueAtTime(0.08, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.05);

        osc.start(now);
        osc.stop(now + 0.05);
      } 
      else if (type === 'double-tick') {
        // WhatsApp sent/blue tick high dual beep
        const playBeep = (time, freq) => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.connect(gain);
          gain.connect(ctx.destination);

          osc.type = 'sine';
          osc.frequency.setValueAtTime(freq, time);

          gain.gain.setValueAtTime(0.0, time);
          gain.gain.linearRampToValueAtTime(0.04, time + 0.01);
          gain.gain.exponentialRampToValueAtTime(0.001, time + 0.08);

          osc.start(time);
          osc.stop(time + 0.08);
        };

        // First beep
        playBeep(now, 1000);
        // Second beep 75ms later
        playBeep(now + 0.075, 1200);
      } 
      else if (type === 'correct') {
        // Ascending pleasant major chord (E5, G#5, B5, E6)
        const notes = [659.25, 830.61, 987.77, 1318.51];
        notes.forEach((freq, i) => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.connect(gain);
          gain.connect(ctx.destination);

          osc.type = 'sine';
          osc.frequency.setValueAtTime(freq, now + i * 0.06);

          gain.gain.setValueAtTime(0.0, now + i * 0.06);
          gain.gain.linearRampToValueAtTime(0.05, now + i * 0.06 + 0.01);
          gain.gain.exponentialRampToValueAtTime(0.001, now + i * 0.06 + 0.25);

          osc.start(now + i * 0.06);
          osc.stop(now + i * 0.06 + 0.25);
        });
      } 
      else if (type === 'incorrect') {
        // Low distorted buzz sound (sawtooth and square combination)
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.connect(gain);
        gain.connect(ctx.destination);

        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(140, now);
        osc.frequency.linearRampToValueAtTime(90, now + 0.35);

        gain.gain.setValueAtTime(0.06, now);
        gain.gain.linearRampToValueAtTime(0.06, now + 0.1);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.35);

        // Simple low-pass filter to make it sound buzzier and less harsh
        const filter = ctx.createBiquadFilter();
        filter.type = 'lowpass';
        filter.frequency.setValueAtTime(400, now);
        
        // Re-route osc -> filter -> gain -> destination
        osc.disconnect();
        osc.connect(filter);
        filter.connect(gain);

        osc.start(now);
        osc.stop(now + 0.35);
      } 
      else if (type === 'victory') {
        // Celebratory major arpeggio fanfare ending on a spark chord
        const fanfareNotes = [261.63, 329.63, 392.00, 523.25, 659.25, 783.99, 1046.50];
        fanfareNotes.forEach((freq, i) => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.connect(gain);
          gain.connect(ctx.destination);

          osc.type = 'triangle';
          osc.frequency.setValueAtTime(freq, now + i * 0.1);

          const duration = i === fanfareNotes.length - 1 ? 0.8 : 0.25;
          const maxVol = i === fanfareNotes.length - 1 ? 0.08 : 0.04;

          gain.gain.setValueAtTime(0.0, now + i * 0.1);
          gain.gain.linearRampToValueAtTime(maxVol, now + i * 0.1 + 0.02);
          gain.gain.exponentialRampToValueAtTime(0.001, now + i * 0.1 + duration);

          osc.start(now + i * 0.1);
          osc.stop(now + i * 0.1 + duration);
        });
      }
    } catch (e) {
      console.warn("Audio Context error: Sound could not play due to browser user-gesture restrictions.", e);
    }
  }, []);

  return {
    playClick: () => playSound('click'),
    playDoubleTick: () => playSound('double-tick'),
    playCorrect: () => playSound('correct'),
    playIncorrect: () => playSound('incorrect'),
    playVictory: () => playSound('victory'),
    toggleMute,
    isMuted
  };
};
