# -*- coding: utf-8 -*-
"""
Created on Mon Jul 22 13:50:02 2019

@author: qt7b6
"""

from matplotlib import pyplot as plt 
#import numpy as np
import pandas as pd
import seaborn as sns


data = pd.read_csv('lane change.csv')



sns.distplot(data['LR1'],kde=True,bins=12)
sns.distplot(data['LR2'],kde=True,bins=12)
sns.distplot(data['LR3'],kde=True,bins=12)
sns.distplot(data['RL1'],kde=True,bins=12)
sns.distplot(data['RL2'],kde=True,bins=12)
sns.distplot(data['RL3'],kde=True,bins=12)

plt.legend(['Left_Right_1','Left_Right_2','Left_Right_3','Right_Left_1','Right_Left_2','Right_Left_3'])
plt.xlabel('Cross Track Error: Inches')
plt.title('(b): Lane Changing Test')

plt.rcParams['figure.dpi'] = 600