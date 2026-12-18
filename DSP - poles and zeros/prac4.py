#!/usr/bin/env python
# coding: utf-8

# # CCE 3206 - Digital Signal Processing 
# ## Practical 4: Poles and Zeros 
# ### Name: Dave Galea
# ### ID: 0283404L

# # Task 1

# ### a)jupyter nbconvert --to python prac4.ipynb

# In[2]:


from scipy import signal
z1 = 0
p1 = [0.2, 0.8, 1, 1.1, -0.8, -1]
G = 1
# parameters: array of zeros, array of poles, gain
systems_t1 = [] 
for p in p1:
    systems_t1.append(signal.dlti([z1], [p], G))


# ### b)

# In[3]:


import numpy as np
import matplotlib.pyplot as plt
#plot on matplotlib axis ax
fig, axes = plt.subplots(2, 3, figsize=(15, 8))

for p, system, ax in zip(p1, systems_t1, axes.flat):
    # impulse response with 20 points
    n, h = system.impulse(n=20)
    h = np.squeeze(h)

    ax.stem(n, h)
    ax.set_title(f"p1 = {p}")
    ax.set_xlabel("n")
    ax.set_ylabel("h(n)")
    ax.grid(True)

fig.suptitle("Impulse Responses")
plt.tight_layout()
plt.show()



# ### c)

# In[4]:


#plot on matplotlib axis ax
fig, axes = plt.subplots(2,3, figsize=(15,8))

for p, system, ax in zip(p1, systems_t1, axes.flat):
    # 256 frequency points from -pi to pi 
    w = np.linspace(
        -np.pi, np.pi,
        num=256 # removed endpoint = False to make p = -1 plot symmetrical 
    )
    _, H = system.freqresp(w)
    ax.plot(w, abs(H))
    ax.set_title(f"p1 = {p}")
    ax.set_xlabel(r"$\omega$ (rad/sample)")
    ax.set_ylabel(r"$|H(\omega)|$")
    ax.grid(True)

fig.suptitle("Magnitude Frequency Responses")
plt.tight_layout()
plt.show()


# ### d)
# **Time domain response** 
# 
# From the impulse response plots, it can be observed that for cases where the poles lie *inside* the unit circle $(|p|<1)$, the system is stable, and has the response decay towards zero. The closer the pole is to the unit circle, the slower the rate of decay. 
# 
# On the other hand, when poles are *outside* of the unit circle, the system is unstable, and this can be noted by the response constantly increasing. It is for this reason that the magnitude frequency plot obtained for $p_1 = 1.1$ is not physically meaningful, since the plot suggests that the sytem has a finite gain of 10 at $\omega=0$, whereas an unstable system can produce an unbounded output from an bounded input. The plot therefore does not accurately depict physical system behaviour. 
# 
# In contrast, when the positive poles lie *exactly on* the unit circle, the impulse response remains constant in magnitude, resulting in an infinite summation of its absolute values. Since BIBO stability requires the impulse response to be absolutely summable, a system with such poles on the unit circle is not BIBO stable.
# 
# Regarding negative poles, they produced alternating responses, while all positive poles produces non-alternating responses. 
# 
# **Magnitude frequency response**
# 
# From the Magnitude frequency plots, it can be observed that the positive poles all peak at around $\omega=0$, whilst the negative poles peak at around $\omega= \pm\pi$. 
# 
# As the poles approach the unit cirlce, the peaks become narrower and higher, demonstrating increase frequency selectivity. Eventually, for poles which are on the unit circle, the theoretical magnitude becomes infinity, demonstrated by the fact that for $p=1$ and $p=-1$, the magnitude grows and peaks at much higher points than for other plots. 

# # Task 2 

# In[5]:


### a) 
from scipy import signal
z1 = [0.2, 0.8, 1, 1.1, -0.8, -1]
p1 = 0
G = 1
# parameters: array of zeros, array of poles, gain
systems_t2 = [] 
for z in z1:
    systems_t2.append(signal.dlti([z], [p1], G))

### b)
import numpy as np
import matplotlib.pyplot as plt
#plot on matplotlib axis ax
fig, axes = plt.subplots(2, 3, figsize=(15, 8))

for z, system, ax in zip(z1, systems_t2, axes.flat):
    # impulse response with 20 points
    n, h = system.impulse(n=20)
    h = np.squeeze(h)

    ax.stem(n, h)
    ax.set_title(f"z1 = {z}")
    ax.set_xlabel("n")
    ax.set_ylabel("h(n)")
    ax.grid(True)

fig.suptitle("Impulse Responses")
plt.tight_layout()
plt.show()


### c)
#plot on matplotlib axis ax
fig, axes = plt.subplots(2,3, figsize=(15,8))

for z, system, ax in zip(z1, systems_t2, axes.flat):
    # 256 frequency points from -pi to pi 
    w = np.linspace(
        -np.pi, np.pi,
        num=256, endpoint=False
    )
    _, H = system.freqresp(w)
    ax.plot(w, abs(H))
    ax.set_title(f"z1 = {z}")
    ax.set_xlabel(r"$\omega$ (rad/sample)")
    ax.set_ylabel(r"$|H(\omega)|$")
    ax.grid(True)

fig.suptitle("Magnitude Frequency Responses")
plt.tight_layout()
plt.show()


# ### Comments 
# **Time domain response** 
# 
# From the impulse response plots, it can be seen that all plots have two distinct, non zero points; the first point is always 1, and the second point is always equal to $-z_1$. From this, it results that the second point is always positive for negative zeros, and negative for positive zeros. 
# 
# **Magnitude frequency response**
# 
# Positive zeros produce increased attenuation around $\omega=0$, demonstrating high-pass behaviour, while negative zeros produce increased attenuation around $\omega=\pm\pi$, demonstrating low-pass behaviour.
# 
# As zeros approach the unit circle, the level of attenuation increases, until eventually, when the zero is on the unit circle, complete attenuation occurs. This is demonstrated by the plots of $z_1= 1$ being attenuated completely at $\omega=0$ and $z_1=-1$ being attenuated completely at $\omega=\pm\pi$
# 

# # Task 3 

# In[6]:


fig1, axes1 = plt.subplots(2, 3, figsize=(15, 8)) # task 1 
fig2, axes2 = plt.subplots(2, 3, figsize=(15, 8)) # task 2 

vals = [0.2, 0.8, 1, 1.1, -0.8, -1]

for p, z, s1, s2, ax1, ax2 in zip(
    vals, vals, systems_t1, systems_t2, axes1.flat, axes2.flat
):
    # Varying poles (task 1)
    # step response with 20 points 
    n, y = s1.step(n=20)
    y = np.squeeze(y)
    # Replace y(n) with y(n) - y(n - 10)
    y[10:] -= y[:-10]
    ax1.stem(n, y)
    ax1.set_title(f"p1 = {p}")
    ax1.set_xlabel("n")
    ax1.set_ylabel("y(n)")
    ax1.grid(True)


    # Varying zeros (task 2)
    # step response with 20 points 
    n, y = s2.step(n=20)
    y = np.squeeze(y)
    # Replace y(n) with y(n) - y(n - 10)
    y[10:] -= y[:-10]
    ax2.stem(n, y)
    ax2.set_title(f"z1 = {z}")
    ax2.set_xlabel("n")
    ax2.set_ylabel("y(n)")
    ax2.grid(True)

fig1.suptitle("Time response: Varying Poles (task 1)")
fig1.tight_layout()
fig2.suptitle("Time response: Varying Zeros (task 2)")
fig2.tight_layout()
plt.show()


# #### Comments 
# **Time domain response: Varying poles**
# 
# In contrast to Task 1, where a unit impulse was used as the input, a 10-point pulse is now used.
# 
# For positive poles inside the unit circle($|p|<1$), rather than having immediate decay like in task 1, the response increases during the pulse and then decay once the pulse ends. 
# 
# For the positive poles on the unit circle ($p=1$), the response increases to 10, and remains constantly 10 even after the pulse ends. 
# 
# Regarding negative poles, rather than alternating between positive and negative values, they alternate around a positive value during the pulse, and proceed to alternate between a positive and negative value after the pulse has ended. For negative poles on the unit cirlce, the response alternates between a positive value and zero during the pulse, and remains zero after the pulse due to the even number of input samples, resulting in the cancellation of the individual impulse responses.
# 
# **Time domain response: Varying zeros**
# 
# In contrast to task 2, where all the plots had two distinct non zero points, the plots in task 3 now have an equal, constant portion that distingushes between the beginning and the end of the pulse. For $1\leq n\leq 9$, the points are always equal to $1-z_1$, whilst the point at $n=10$ is always equal to $-z_1$. From $n\geq 11$ onwards, the points are always 0, similarly to task 2. 

# # Task 4 

# In[7]:


from scipy import signal

zeros = [0, 0]
poles = [
    (-0.9, -0.9),
    (-0.9, 0.9),
    (1, 1),
    (-1, 1),
    (0.9 * (np.exp((1j * np.pi)/6)), 0.9 * (np.exp((-1j * np.pi)/6))),
    (np.exp((1j * np.pi)/6), np.exp((-1j * np.pi)/6)),
    (1.1 * (np.exp((1j * np.pi)/6)), 1.1 * (np.exp((-1j * np.pi)/6)))
]

G = 1
systems_t4 = []

for p in poles:
    systems_t4.append(signal.dlti(zeros, list(p), G))

# Time ===========================================================
fig, axes = plt.subplots(2, 4, figsize=(18, 8))

for p, system, ax in zip(poles, systems_t4, axes.flat):
    n, h = system.impulse(n=100)
    h = np.squeeze(h)

    ax.stem(n, h)
    ax.set_title(f"p1 = {p[0]:.2f}, p2 = {p[1]:.2f}")
    ax.set_xlabel("n")
    ax.set_ylabel("h(n)")
    ax.grid(True)
axes.flat[7].axis("off") # hide the empty 8th plot 

fig.suptitle("Impulse Responses")
plt.tight_layout()
plt.show()

# Frequency ======================================================
fig, axes = plt.subplots(2, 4, figsize=(18, 8))

for p, system, ax in zip(poles, systems_t4, axes.flat):
    w = np.linspace(
        -np.pi, np.pi,
        num=256, endpoint=False
    )
    _, H = system.freqresp(w)

    ax.plot(w, abs(H))
    ax.set_title(f"p1 = {p[0]:.2f}, p2 = {p[1]:.2f}")
    ax.set_xlabel(r"$\omega$ (rad/sample)")
    ax.set_ylabel(r"$|H(\omega)|$")
    ax.grid(True)
axes.flat[7].axis("off") # hide the empty 8th plot 

fig.suptitle("Magnitude Frequency Responses")
plt.tight_layout()
plt.show()


# # Task 5 

# In[8]:


zeros = [
    np.exp(1j * np.pi/2),
    np.exp(-1j * np.pi/2)
]
poles = [
    0.9 * (np.exp((1j * 3*np.pi)/4)),
    0.9 * (np.exp((-1j * 3*np.pi)/4))
]
G = 1

system_t5 = signal.dlti(zeros, poles, G)

# Time ===========================================================
fig, ax = plt.subplots()

n, h = system_t5.impulse(n=100)
h = np.squeeze(h)

ax.stem(n, h)
ax.set_title("Impulse Response")
ax.set_xlabel("n")
ax.set_ylabel("h(n)")
ax.grid(True)

plt.tight_layout()
plt.show()

# Frequency ====================================================
fig, ax = plt.subplots()

w = np.linspace(
    -np.pi, np.pi,
    num=256, endpoint=False
)
_, H = system_t5.freqresp(w)

ax.plot(w, abs(H))
ax.set_title("Magnitude Frequency Response")
ax.set_xlabel(r"$\omega$ (rad/sample)")
ax.set_ylabel(r"$|H(\omega)|$")
ax.grid(True)

plt.tight_layout()
plt.show()

# Null Freqs =================================================
for n in range(len(w)):
    if abs(H[n]) == 0:
        print(f"Null frequency at {w[n]}")

# Peak Freqs =================================================
for n in range(len(w)):
    if (abs(H[n]) >= abs(H[n-1]) and 
        abs(H[n]) >= abs(H[n+1]) and
        abs(H[n]) >= 1): # >= 1 because 0 was being detected with my maxima logic

            print(f"Peak frequency at {w[n]}")



# ### Comments 
# **Impulse Response**
# From the plot, it can be observed that the response ossilates, alternating between a positive and negative value. It gradually decays towards zero. This is expected since the poles have a magnitude of 0.9, and thus lie inside the unit circle.
# 
# **Magnitude Frequency Response** 
# From the plot, it can be observed that *null frequencies* happen at $\omega= \pm1.5708$. This corresponds to the angles of the complex conjugate zeros ($\pm\pi/2$). Since the zeros have a magnitude of 1, as seen similarly in task 2, complete attenuation occurs. 
# 
# The *peak frequencies* occur at approximately $\omega= \pm2.3807$. This is close to the angles of the complex conjugate poles $\pm 3 \pi/4\approx\pm 2.3562$. This agrees with task 1, where the highest gain produced by poles is near the corresponding angular frequency.
# 

# # Task 6 

# In[9]:


# Filter Design ================================================
Fs = 44100
F0 = 1000

w0 = (2*np.pi * F0)/ Fs # angle of zero at which frequency is removed

# from task 2, we see magnitude 1 (on unit circle) completely attenuates 
zeros = [
    1 * np.exp(1j * w0),
    1 * np.exp(-1j * w0)
]
# closer r to 1, greater the gain. if >= 1, unstable 
r_p = [0.5, 0.9, 0.95, 0.99, 0.999, 1, 1.1, 2] # for changing pole magintudes 
poles = []
for r in r_p:
    poles.append((r * (np.exp(1j * w0)), r * (np.exp(-1j * w0))))

G = 1
systems_t6 = []

for p in poles:
    systems_t6.append(signal.dlti(zeros, list(p), G))


# Impulse response ===============================================
fig, axes = plt.subplots(2, 4, figsize=(15, 8))

for r, system, ax in zip(r_p, systems_t6, axes.flat):
    n, h = system.impulse(n=1000)
    h = np.squeeze(h)

    ax.stem(n, h)
    ax.set_title(f"r = {r}")
    ax.set_xlabel("n")
    ax.set_ylabel("h(n)")
    ax.grid(True)

fig.suptitle("Impulse Responses")
plt.tight_layout()
plt.show()


# Frequency response ==============================================
fig, axes = plt.subplots(2, 4, figsize=(15, 8))

for r, system, ax in zip(r_p, systems_t6, axes.flat):
    w = np.linspace(
        -np.pi, np.pi,
        num=44100, endpoint=False
    )
    F = w * Fs / (2 * np.pi)
    _, H = system.freqresp(w)

    ax.plot(F, abs(H))
    ax.set_title(f"r = {r}")
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel(r"$|H(\omega)|$")
    ax.grid(True)

fig.suptitle("Magnitude Frequency Responses")
plt.tight_layout()
plt.show()


# In[11]:


# Responses of chosen filter
chosen_filter = systems_t6[r_p.index(0.999)]
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# Impulse response
n, h = chosen_filter.impulse(n=1000)
h = np.squeeze(h)

axes[0].stem(n, h)
axes[0].set_title("Impulse Response")
axes[0].set_xlabel("n")
axes[0].set_ylabel("h(n)")
axes[0].grid(True)

# Magnitude frequency response
w = np.linspace(-np.pi, np.pi, num=44100, endpoint=False)
F = w * Fs / (2 * np.pi)
_, H = chosen_filter.freqresp(w)

axes[1].plot(F, abs(H))
axes[1].set_title("Magnitude Frequency Response")
axes[1].set_xlabel("Frequency (Hz)")
axes[1].set_ylabel(r"$|H(\omega)|$")
axes[1].set_xlim(-3000, 3000)
axes[1].grid(True)

fig.suptitle("Chosen Filter (r = 0.999)")
plt.tight_layout()
plt.show()


# In[ ]:


# now select the filter and pass signal through it
chosen_filter = systems_t6[r_p.index(0.999)]

n = np.arange(2 * Fs) # number of samples 
freqs = [500, 995, 999, 1000, 1001, 1005, 1500]

fig, axes = plt.subplots(4, 2, figsize=(15, 10))

for freq, ax in zip(freqs, axes.flat):
    # gen signal
    x = np.cos(n * (2*np.pi * freq)/Fs)

    # filter the signal
    n, y = chosen_filter.output(x, n)
    y = np.squeeze(y)

    # show outcome for each frequency
    ax.plot(n, x, label="Input")
    ax.plot(n, y, label="Output")
    ax.set_title(f"Frequency = {freq} Hz")
    ax.set_xlabel("n")
    ax.set_ylabel("Amplitude")
    ax.set_xlim(44100,44300)
    ax.legend()
    ax.grid(True)

axes.flat[-1].axis("off")

plt.tight_layout()
plt.show()


# ### Comments
# **Choice of Poles and Zeros**
# 
# For a choice of pole, I chose a pole with magnitude as close as possible to 1, but not equal to or above it, so that the response remains bounded and still decays towards zero. I found that $r=0.999$ was a good balance between not taking excessive time to decay, as shown in the impulse response plot and still being very precise in which frequencies are attenuated. 
# 
# The magnitude response plots also confirm that $r=0.999$ produced the narrowest notch amongs suitable options, whilst minimising the attenuation of surrounding frequencies, which is what we aim for.
# 
# For a choice of zeros, a magnitude of 1 was chosen, since it was observed in task 2 that zeros lying on the unit circle result in complete attenuation at their corresponding frequencies. Since the frequency to be removed was 1000 Hz, the corresponding angle of the zeros was calculated with:
# $$
# \omega_0 = \frac{2\pi F_0}{F_s} = \frac{2\pi(1000)}{44100} \approx 0.14248 \text{ rad/sample}
# $$
# The zeros were therefore placed at $e^{\pm j0.14248}$, forming a complex conjugate pair. The magnitude frequency response plots confirm that complete attenuation occurs at $\pm 1000$ Hz.
# 
# 
# **Filter effectiveness**
# 
# The Filter completely attenuates 1000Hz, meaning it is effective. Additionally, it still preserves most of the surrounding frequencies. As shown in the plots, even frequencies at $\pm 5 Hz$ away dont get attenuated to even half their  original amplitude, and while frequencies $\pm 1Hz$ away get attenuated more heavily, they still produce measurable amplitude. 
# 
# **Trade-offs**
# As mentioned before, a trade off was made when balancing decay rate, and precision. Whilst a pole magnitude closer to 1 allows for higher precision of attenuation, as noted before, it comes at the expensive of a longer settling time due to a slower rate of decay.
