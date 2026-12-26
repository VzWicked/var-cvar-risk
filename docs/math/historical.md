# Historical VaR and CVaR

## 1. Idea

Take the past daily portfolio returns, sort them from worst to best, and read the risk directly off the worst days.
We do **not** assume the returns follow a Gaussian (normal) distribution: no $\sigma$, no 1.645.
The one big assumption is that the future behaves like the past.

## 2. Notation and sign convention

| Symbol | Meaning |
|---|---|
| $R_t$ | portfolio return on day $t$ |
| $n$ | number of days in the sample |
| $L_t = -R_t$ | loss on day $t$ |
| $\alpha$ | confidence level, e.g. 0.95 |
| $q_{1-\alpha}$ | the $(1-\alpha)$ quantile of the returns: a fraction $1-\alpha$ of days are at or below it |

**Sign convention:** we flip the sign so that a loss is a positive number and a gain is a negative loss.
Example: VaR = 1.026% means "we lose 1.026%", not "−1.026%".

## 3. Value at Risk (VaR)

VaR is the loss on the cut-off day: on a fraction $1-\alpha$ of days (e.g. 5%), the loss is at least this big.

$$
\text{VaR}_\alpha = -\,q_{1-\alpha}(R)
$$

**Quantile convention:** sort the returns from smallest to largest and number them $0, 1, \dots, n-1$.
The quantile sits at position $(1-\alpha)(n-1)$. If that position is not a whole number, interpolate linearly between the two neighbours (this is what `np.quantile` does by default).

## 4. Conditional VaR (CVaR)

CVaR (also called Expected Shortfall) is the average loss on the days at or below the VaR cut-off, i.e. "when a bad day happens, how bad is it on average?"

$$
\text{CVaR}_\alpha = -\,\frac{1}{k} \sum_{t \,:\, R_t \le q_{1-\alpha}} R_t
$$

where $k$ is the number of days with $R_t \le q_{1-\alpha}$. CVaR is always at least as big as VaR.

## 5. Worked example

We are given 11 daily portfolio returns (%) and $\alpha = 0.9$, and we want $\text{VaR}_{90\%}$ and $\text{CVaR}_{90\%}$.
VaR at 90% is the loss threshold such that roughly 90% of days lose less than it (or gain), and roughly 10% of days lose at least that much.

**Data:** 2, −1, −6, 0.5, 1, −2, 3, −0.5, 0, −1.5, 1.5 (so $n = 11$)

**Sorted (smallest to largest):** −6, −2, −1.5, −1, −0.5, 0, 0.5, 1, 1.5, 2, 3

**Position of the quantile:** $(1-\alpha)(n-1) = 0.1 \times 10 = 1$. This is a whole number, so there is no interpolation. Counting from 0 (Python notation), position 1 is the second element, so $q_{0.1} = -2\%$.

$$
\text{VaR}_{90\%} = -q_{0.1} = -(-2\%) = 2\%
$$

**Tail days:** the returns $\le -2\%$ are −6 and −2, so $k = 2$.

$$
\text{CVaR}_{90\%} = -\frac{(-6) + (-2)}{2} = 4\%
$$

**What if the worst day becomes −20% instead of −6%?** The cut-off day is still −2%, so VaR stays at 2%. But the tail average changes:

$$
\text{CVaR}_{90\%} = -\frac{(-20) + (-2)}{2} = 11\%
$$

VaR is blind to how bad the losses beyond the cut-off are; CVaR sees them.

## 6. Strengths and weaknesses

**Strengths**
- No distribution assumption: fat tails are captured automatically because real crash days are used (on our 60/40 portfolio, historical 99% VaR is 1.906% vs 1.616% for the Gaussian).
- Simple to explain: "sort the days, look at the worst 5%".
- Correlations during crashes are captured as they really happened, not as one average $\rho$.
- CVaR captures the size of losses beyond the cut-off, which VaR ignores (see the −6 → −20 example above).

**Weaknesses**
- It only knows the past: a crash worse than anything in the data window is invisible.
- It needs a lot of data: at 99% with one year (252 days) the tail is only 2–3 days, so one day changes the estimate a lot.
- Every day counts equally: a day in 2008 weighs as much as yesterday (EWMA, later, addresses this).
- VaR alone ignores how bad the tail is: −6% or −20% on the worst day gives the same VaR.
