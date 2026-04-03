# -*- coding: utf-8 -*-
"""
Created on Sun Jul 21 21:07:05 2019

@author: qt7b6
"""

import pandas as pd
import numpy as np
data = pd.read_csv('figure_test1.csv')
import matplotlib.pyplot as plt

fig= plt.figure(figsize = (10,10))

ax1=fig.add_subplot(111)
ax1.scatter(data['Time'],data['CTE'],s=5,c="red",alpha = 0.6)

ax2 = ax1.twinx()
ax2.scatter(data['Time'],data['Speed'],s=5,c="blue",alpha = 0.6)

plt.xticks(range(1, 7), ['33:59.0', '35:42.7', '48:08.6', '50:18.2', '58:56.6','00:49.0'])

plt.show()