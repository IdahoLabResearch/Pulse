> [!WARNING]
> **This repository has been archived and is no longer maintained.**
> The code is provided for historical reference and may contain unpatched
> or unknown vulnerabilities. It should not be used in production systems.

---

# Pulse

Pulse is an anomaly aware downsampling algorithm. While most downsampling algorithms smooth over features in data, Pulse captures and preserves them.

### How to Use Pulse

Given two arrays, `x` and `y`, Pulse downsamples the dataset while preserving any anomalies residing in `y`.

```
from pulse import Pulse

pulse = new Pulse()
downsampled_x, downsampled_y = pulse.downsample(x, y, n)
```

#### Read the Docstring

```
Downsamples uniform data, retaining sparse data like outliers or asymptotes

        Args:
            x (list): A list of x values
            y (list): A list of y values
            n (int): The desired quantity of downsampled records
            threshold (float): **default 90** The desired threshold for changes in data to be considered outliers, as a percentile
            proportion (float): **default 5** Ratio of uniform records to outliers that should be sampled and returned

        Returns:
            tuple: A tuple containing two numpy arrays
                - x (NDArray): A downsampled array of x values
                - y (NDArray): A downsampled array of y values
```

#### Output

The below example has 500,000 records, 10 of which are said to have importance. Pulse identifies these outliers and proceeds to evenly downsample the remaining dataset.

![alt text](/docs/image.png)
