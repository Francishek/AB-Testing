import numpy as np
from scipy.stats import binom

def bootstrap_median_diff(data1, data2, num_iterations=1000, ci=95):
    """
    Computes the bootstrap confidence interval for the difference in medians
    between two datasets.

    This function randomly resamples the two input datasets with replacement
    to simulate the sampling distribution of the difference in medians. It
    calculates the confidence interval for the difference based on the
    bootstrap resamples.

    Parameters:
    -----------
    data1 : array-like
        First dataset.
    data2 : array-like
        Second dataset.
    num_iterations : int, optional (default=1000)
        Number of bootstrap iterations to perform.
    ci : float, optional (default=95)
        The confidence level for the interval (e.g., 95 for a 95% confidence interval).

    Returns:
    --------
    lower : float
        The lower bound of the bootstrap confidence interval.
    upper : float
        The upper bound of the bootstrap confidence interval.
    """
    boot_diffs = []
    n1 = len(data1)
    n2 = len(data2)
    for i in range(num_iterations):
        boot_sample1 = np.random.choice(data1, size=n1, replace=True)
        boot_sample2 = np.random.choice(data2, size=n2, replace=True)
        boot_diffs.append(np.median(boot_sample1) - np.median(boot_sample2))
    lower = np.percentile(boot_diffs, (100 - ci) / 2)
    upper = np.percentile(boot_diffs, 100 - (100 - ci) / 2)
    return lower, upper


def analytical_median_ci(data, confidence_level=0.95):
    """
    Approximate analytical confidence interval for the median using order statistics.

    Args:
        data: The input dataset.
        confidence_level: The desired confidence level. Defaults to 0.95.

    Returns:
        tuple: A tuple containing the lower and upper bounds of the confidence interval.

    """
    data_sorted = np.sort(data)
    n = len(data)
    alpha = 1 - confidence_level

    lower_rank = int(np.ceil(binom.ppf(alpha / 2, n, 0.5))) - 1
    upper_rank = int(np.floor(binom.ppf(1 - alpha / 2, n, 0.5))) - 1

    lower_bound = data_sorted[max(lower_rank, 0)]
    upper_bound = data_sorted[min(upper_rank, n - 1)]
    return lower_bound, upper_bound
