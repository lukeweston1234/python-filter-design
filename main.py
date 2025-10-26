from __future__ import division
 
import numpy as np
import matplotlib.pyplot as plt

def main():

    # Credit to https://tomroelandts.com/articles/how-to-create-a-simple-low-pass-filter
    
    fc = 0.1  # Cutoff frequency as a fraction of the sampling rate (in (0, 0.5)).
    b = 0.08  # Transition band, as a fraction of the sampling rate (in (0, 0.5)).
    N = int(np.ceil((4 / b))) 
    if not N % 2: N += 1  # Make sure that N is odd.
    n = np.arange(N)
    
    # Compute sinc filter.
    h = np.sinc(2 * fc * (n - (N - 1) / 2))
    
    # Compute Blackman window.
    w = 0.42 - 0.5 * np.cos(2 * np.pi * n / (N - 1)) + \
        0.08 * np.cos(4 * np.pi * n / (N - 1))
    
    # Multiply sinc filter by window.
    h = h * w
    
    # Normalize to get unity gain.
    h = h / np.sum(h)

    # Impulse Response (IR)
    plt.figure(figsize=(10, 4))
    plt.stem(n, h)
    plt.title("Impulse Response (IR)")
    plt.xlabel("n (samples)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.tight_layout()

    # Frequency Response (FR)
    freq, H = np.fft.fftfreq(2048, d=1.0), np.fft.fft(h, 2048)
    plt.figure(figsize=(10, 4))
    plt.plot(freq[:1024], 20 * np.log10(np.abs(H[:1024]) / np.max(np.abs(H))))
    plt.title("Frequency Response (FR)")
    plt.xlabel("Normalized Frequency (×π rad/sample)")
    plt.ylabel("Magnitude (dB)")
    plt.grid(True)
    plt.tight_layout()

    plt.show()


if __name__ == "__main__":
    main()
