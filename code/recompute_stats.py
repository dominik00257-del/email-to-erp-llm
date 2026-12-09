"""Recompute H1b-H4b for the evaluation set from per_email_results.csv.
Usage: python recompute_stats.py data/per_email_results.csv   (requires Python >= 3.9, scipy)"""
import csv, sys, math
from scipy.stats import beta, binom, norm
P = sys.argv[1] if len(sys.argv) > 1 else "data/per_email_results.csv"
W = list(csv.DictReader(open(P, encoding="utf-8")))
nom = [w for w in W if w["part"] == "nominal"]
def wilson(k, n, z):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)
R = {}
o = [w for w in nom if w["email_type_true"] == "order"]; k = sum(w["order_created"] == "1" for w in o)
R["H1b"] = dict(k=k, n=len(o), rate=k / len(o), wilson95=wilson(k, len(o), 1.96))
a = [w for w in nom if w["expected_handling"] == "automatic"]; ka = sum(w["order_created"] == "1" for w in a)
R["H1b_expected_automatic"] = dict(k=ka, n=len(a), wilson_one_sided95_lower=wilson(ka, len(a), 1.645)[0])
z = [w for w in nom if w["order_created"] == "1"]; e = sum(w["order_correct"] == "0" for w in z)
R["H2b"] = dict(errors=e, n=len(z), cp_one_sided95_upper=float(beta.ppf(0.95, e + 1, len(z) - e)))
def h3(S):
    n = len(S); L = [w["local_read_correct"] == "1" for w in S]; C = [w["cloud_read_correct"] == "1" for w in S]
    b = sum(l and not c for l, c in zip(L, C)); c = sum(c and not l for l, c in zip(L, C))
    d = (b - c) / n; se = math.sqrt(b + c - (b - c) ** 2 / n) / n; zq = norm.ppf(0.95)
    p = min(1.0, 2 * binom.cdf(min(b, c), b + c, 0.5)) if b + c else 1.0
    return dict(n=n, local=sum(L), cloud=sum(C), diff_pp=100 * d,
                ci90_pp=(100 * (d - zq * se), 100 * (d + zq * se)), mcnemar_exact_p=p, discordant=(b, c))
R["H3b_nominal"] = h3(nom); R["H3b_all"] = h3(W)
R["H4b"] = dict(lost=sum(w["lost"] == "1" for w in W), duplicated=sum(w["duplicated"] == "1" for w in W),
                resubmitted=sum(w["resubmitted_after_failure"] == "1" for w in W),
                idempotent=sum(w["idempotent_on_resubmission"] == "1" for w in W))
if __name__ == "__main__":
    for key, v in R.items(): print(key, v)
