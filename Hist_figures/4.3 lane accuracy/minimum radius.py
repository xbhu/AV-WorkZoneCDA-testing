# -*- coding: utf-8 -*-
"""
Created on Mon Jul 22 14:11:53 2019

@author: qt7b6
"""


from matplotlib import pyplot as plt 
#import numpy as np
import pandas as pd
import seaborn as sns


data = pd.read_csv('minimum radius.csv')



sns.distplot(data['LT1'],kde=True,bins=12)
sns.distplot(data['LT2'],kde=True,bins=12)
sns.distplot(data['LT3'],kde=True,bins=12)
sns.distplot(data['RT1'],kde=True,bins=12)
sns.distplot(data['RT2'],kde=True,bins=12)
sns.distplot(data['RT3'],kde=True,bins=12)

plt.legend(['Left_Turn_1','Left_Turn_2','Left_Turn_3','Right_Turn_1','Right_Turn_2','Right_Turn_3'])
plt.xlabel('Cross Track Error: Inches')
plt.title('(e): Minimum Turn Radius Test')

plt.rcParams['figure.dpi'] = 600