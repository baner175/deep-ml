import math

def norm_q(p: float):
    c = [2.515517,0.802853,0.010328]; d = [1.432788,0.189269,0.001308]
    flag = 1
    if p < 0.5:
        p = 1 - p
        flag = -1
    t = math.sqrt(-2*math.log(1-p))
    phi_inv = t - (c[0] + c[1]*t + c[2]*t**2)/(1 + d[0]*t + d[1]*t**2 + d[2]*t**3)
    return flag*phi_inv

def norm_p(x: float):
    return 0.5*(1+math.erf(x/math.sqrt(2)))
    

def calculate_power(effect_size: float, sample_size_per_group: int, alpha: float = 0.05, two_tailed: bool = True) -> float:
    """
    Calculate statistical power for a two-sample z-test.
    
    Parameters:
    effect_size: Cohen's d (standardized effect size)
    sample_size_per_group: Number of observations per group
    alpha: Significance level (default 0.05)
    two_tailed: Whether the test is two-tailed (default True)
    
    Returns:
    Statistical power as a float rounded to 4 decimal places
    """
    n = sample_size_per_group
    lam = effect_size * math.sqrt(n/2)
    if two_tailed:
        z_c = norm_q(1-alpha/2)
        pow_val = 1 - norm_p(z_c - lam) + norm_p(-z_c-lam)
    else:
        z_c = norm_q(1-alpha)
        pow_val = 1 - norm_p(z_c - lam)
    
    return pow_val
