# Copyright 2025, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import numpy as np


class Pulse:

    @staticmethod
    def downsample(
        x: list, y: list, n: int, threshold: float = 90, proportion: int = 5
    ) -> tuple[np.ndarray, np.ndarray]:
        """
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
        """

        if len(x) != len(y):
            raise IndexError("Input x and y lists must be the same length")

        if (len(x) < n) | (len(x) == n) | (n <= 0):
            raise ValueError(
                f"You are trying to downsample to n={n}, which is either greater than or equal to the length of your input data, or less than or equal to zero"
            )

        if (threshold < 0) | (threshold > 100) | (threshold == 0):
            raise ValueError(
                f"Threshold is expressed as a percentage, and cannot be less than or equal to 0, or more than 100. The threshold filters outliers not meeting this percentile"
            )

        if (proportion < 0) | (proportion == 0):
            raise ValueError(
                f"Proportion cannot be less than or equal to zero. The inverse of this value is the ratio of outliers in n compared to uniform data"
            )

        x = np.array(x)
        y = np.array(y)

        y_diff: np.ndarray = np.abs(np.diff(y))

        # Find outliers by taking the top percentile changes
        outliers: np.ndarray = (
            np.where(y_diff > np.percentile(y_diff, threshold))[0] + 1
        )

        # Select the n // proportion most significant outliers
        if len(outliers) > 0:
            significance = np.amax([np.abs(np.diff(y[outliers]))], axis=0)
            outliers = outliers[np.argsort(significance)][-(n // proportion):]

        # Evenly sample m records to achieve a total of n
        m: int = n - len(outliers)

        if len(outliers) < n:
            m = n - len(outliers)

            # Mask over indices that are already outliers
            mask: np.ndarray = np.ones(len(x), dtype=bool)
            mask[outliers] = False
            indices: np.ndarray = np.where(mask)[0]

            # Interpolate over the remaining set of data
            if len(indices) > 1:
                interp = np.linspace(0, len(indices) - 1, m, dtype=int)
                interp = indices[interp]
            else:
                interp = np.array([], dtype=int)

            indices: np.ndarray = np.concatenate([outliers, interp])

        # Extract downsampled time
        return x[indices], y[indices]
