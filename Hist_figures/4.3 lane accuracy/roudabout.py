# -*- coding: utf-8 -*-
"""
Created on Mon Jul 22 14:00:58 2019

@author: qt7b6
"""

from matplotlib import pyplot as plt 
#import numpy as np
import pandas as pd
import seaborn as sns


data = pd.read_csv('roundabout.csv')



sns.distplot(data['CTE1'],kde=True,bins=15)
sns.distplot(data['CTE2'],kde=True,bins=15)
sns.distplot(data['CTE3'],kde=True,bins=15)


plt.legend(['Test1','Test2','Test3'])
plt.xlabel('Cross Track Error: Inches')
plt.title('(d): Roundabout Test')

plt.rcParams['figure.dpi'] = 600