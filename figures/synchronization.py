#%%
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1002)
src_dur = 5000
src_fs = 1000
src_amp = 5

src_t = np.arange(src_dur*src_fs) / src_fs
src_y = np.zeros(len(src_t))

pulse_dur = .248 / 2
set_int_dur = pulse_dur*2
rand_int_durs = pulse_dur * 2 * np.arange(2, 10)
jitter = 1e-3

next_rand = True
t_gen = -0.11623560204057048
while t_gen < src_dur:
    t_step = np.random.choice(rand_int_durs) if next_rand else set_int_dur
    t_step += np.random.uniform(-jitter, jitter)
    t_gen += t_step
    next_rand = not next_rand
    src_start = np.searchsorted(src_t, t_gen)
    src_end = np.searchsorted(src_t, t_gen + pulse_dur)
    src_y[src_start:src_end] = src_amp

#%%

from scipy.interpolate import interp1d
src_interp = interp1d(src_t, src_y, kind='linear')
def sampleSync(start, end, fs, slope):
    t = np.arange(start, end, 1/fs) # Samples in src time
    sync = src_interp(t) # Sample the src signal
    t = (t - t[0]) * slope # Skew the clock into sampled time
    return t, sync

a_start = 2.1
a_end = 10
t_a, y_a = sampleSync(a_start, a_end, 200, 1)
y_a = y_a > .5

b_start = 4.2
b_end = 11.5
t_b, y_b = sampleSync(b_start, b_end, 100, 1/1.1)
y_b = y_b > .5


plt.figure(figsize=(8,4))
# add sampling windows
plt.axvline(a_start, color='C0', linestyle='--')
plt.axvline(a_end, color='C0', linestyle='--')
plt.fill_betweenx([7.5, 9], a_start, a_end, color='C0', alpha=.5)
plt.text(a_start + .1, 8.5, 'Recording A (200Hz)', fontsize=12, color='C0')
plt.axvline(b_start, color='C1', linestyle='--')
plt.axvline(b_end, color='C1', linestyle='--')
plt.fill_betweenx([7, 5.5], b_start, b_end, color='C1', alpha=.5)
plt.text(b_start + .1, 6.5, 'Recording B (100Hz - 1/1.1 skew)', fontsize=12, color='C1')
plt.plot(src_t, src_y, color='k')
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)')
plt.title('Pulse Train')
plt.yticks([0, 5])
plt.xlim([2, 12])
plt.savefig('pulse_train.svg')
plt.show()


plt.figure(figsize=(8,4))
plt.plot(t_a, y_a)#, markerfmt='C0o', basefmt='C0-', linefmt='C0-')
plt.plot(t_b + 2, y_b - 1.5)#, markerfmt='C1o', basefmt='C1-', linefmt='C1-', bottom=-1.5)
plt.xlabel('Reported Time (s)')
plt.ylabel('Bit Value')
plt.title('Sampled Signals')
plt.legend(['Recording A (200Hz)', 'Recording B (100Hz - 1/1.1 skew)'])
plt.yticks([-1.5, -.5, 0, 1], ['0', '1', '0', '1'])
plt.savefig('sampled_signals.svg')
plt.show()

y_a_edges = np.nonzero(np.diff(y_a.astype(int))==1)[0][4::2]+1
y_b_edges = np.nonzero(np.diff(y_b.astype(int))==1)[0][:-4:2]+1
t_a_edges = (t_a[y_a_edges] + t_a[y_a_edges-1]) / 2 
t_b_edges = (t_b[y_b_edges] + t_b[y_b_edges-1]) / 2

plt.figure(figsize=(8,4))
plt.plot(t_a, y_a)
plt.plot(t_b, y_b - 1.5)
for i in range(len(y_a_edges)):
    plt.plot([t_a_edges[i], t_b_edges[i]], [y_a[y_a_edges[i]], y_b[y_b_edges[i]] - 1.5], 'r-x')
plt.xlabel('Samples')
plt.ylabel('Bit Value')
plt.title('Sampled Signals')
plt.legend(['Recording A (200Hz)', 'Recording B (100Hz)'])
plt.yticks([-1.5, -.5, 0, 1], ['0', '1', '0', '1'])
plt.savefig('sampled_signals_sync.svg')
plt.show()

from scipy.stats import linregress
slope, intercept, r_value, p_value, std_err = linregress(t_b_edges, t_a_edges)
print(f'Slope: {slope}, Intercept: {intercept}')

plt.figure()
plt.scatter(t_b_edges, t_a_edges, color='r', s=20, label='Matched Timestamps')
plt.plot(np.arange(0,6), slope*np.arange(0,6) + intercept, 'k--', label='Linear Fit')
plt.text(.7,6, f't_a = {slope:.4f} * t_b + {intercept:.4f}', fontsize=12)
plt.xlabel('Recording B Time (s)')
plt.ylabel('Recording A Time (s)')
plt.title('Synchronization Linear Fit')
plt.legend()
plt.savefig('synchronization_fit.svg')
plt.show()

plt.figure(figsize=(8,4))
plt.plot(t_a, y_a)
plt.plot(t_b * slope + intercept, y_b - 1.5)
plt.xlabel('Time (s)')
plt.ylabel('Bit Value')
plt.title('Synchronized Signals')
plt.legend(['Recording A (200Hz)', 'Recording B (100Hz)'])
plt.yticks([-1.5, -.5, 0, 1], ['0', '1', '0', '1'])
plt.savefig('synchronized_signals.svg')
plt.show()


#%%

a_start = 2
a_end = 4990
t_a, y_a = sampleSync(a_start, a_end, 200, 1)
y_a = y_a > .5

b_start = 2
b_end = 4990
t_b, y_b = sampleSync(b_start, b_end, 100, 1/1.1)
y_b = y_b > .5

y_a_edges = np.nonzero(np.diff(y_a.astype(int))==1)[0][::2]+1
y_b_edges = np.nonzero(np.diff(y_b.astype(int))==1)[0][::2]+1


t_a_edges = (t_a[y_a_edges] + t_a[y_a_edges-1]) / 2 
t_b_edges = (t_b[y_b_edges] + t_b[y_b_edges-1]) / 2

num_repeats = 1000
num_samples = []
slopes = []
intercepts = []

for i in np.arange(10, 2000, 20):
    num_samples.append(i)
    slopes.append([])
    intercepts.append([])
    for _ in range(num_repeats):
        samples = np.random.choice(len(t_a_edges), i, replace=False)
        slope, intercept, r_value, p_value, std_err = linregress(t_b_edges[samples], t_a_edges[samples])
        slopes[-1].append(slope)
        intercepts[-1].append(intercept)

num_samples = np.array(num_samples)
slopes = np.array(slopes)
intercepts = np.array(intercepts)
real_slope = 1.1
real_intercept = np.abs(b_start - a_start)


# %%

slope_error = np.abs(slopes - real_slope)
avg_slope_error = np.mean(slope_error, axis=1)
std_slope_error = np.std(slope_error, axis=1)

intercept_error = np.abs(intercepts - real_intercept)
avg_intercept_error = np.mean(intercept_error, axis=1)
std_intercept_error = np.std(intercept_error, axis=1)
plt.figure(figsize=(12,4))
plt.subplot(121)
plt.loglog(num_samples, avg_slope_error, 'k')
plt.fill_between(num_samples, avg_slope_error - std_slope_error, avg_slope_error + std_slope_error, color='k', alpha=.5)
plt.xlabel('Number of Samples')
plt.ylabel('Error (seconds per second)')
plt.title('Skew Estimation Error (5000s Simulation)')
plt.grid()
plt.subplot(122)
plt.loglog(num_samples, avg_intercept_error, 'k')
plt.fill_between(num_samples, avg_intercept_error - std_intercept_error, avg_intercept_error + std_intercept_error, color='k', alpha=.5)
plt.xlabel('Number of Samples')
plt.ylabel('Error (seconds)')
plt.title('Offset Estimation Error (5000s Simulation)')
plt.grid()
plt.savefig('synchronization_error.svg')
plt.show()
# %%

