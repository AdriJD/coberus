"""
Unittests for pipeline.py
"""

import unittest
import numpy as np

import healpy as hp

from coberus import pipeline

class TestPipeLine(unittest.TestCase):

    def test_get_alm_subsets(self):

        lmax = 500

        subset_idxs = pipeline.get_alm_subsets(lmax, n_subset=5, lmax_switch=20)

        print(np.bincount(subset_idxs))
        print(subset_idxs)

        assert False
        
        
        
        


