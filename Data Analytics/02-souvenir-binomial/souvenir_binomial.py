from scipy.stats import binom
print("P(all 10 buy):", binom.pmf(10, 10, 0.8))
print("P(at most 7 buy):", binom.cdf(7, 10, 0.8))
