from scipy.stats import chi2_contingency
chi2, p, dof, exp = chi2_contingency([[15, 9], [16, 15]], correction=False)
print("chi2:", chi2, "p:", p, "dof:", dof)
print("Reject H0: promotion depends on company" if p < 0.05 else "Fail to reject H0: promotion is independent of company")
