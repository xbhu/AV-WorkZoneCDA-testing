# -*- coding: utf-8 -*-
"""
Created on Mon Jul 22 10:22:57 2019

@author: qt7b6
"""
from matplotlib import pyplot as plt 
#import numpy as np
import pandas as pd
import seaborn as sns
data1 = pd.read_csv('test1_run1.csv')
data2 = pd.read_csv('test1_run2.csv')
data3 = pd.read_csv('test1_run3.csv')


#plt.hist(data1['CTE'], bins=50,histtype = "stepfilled",color = 'blue',alpha=0.3, label = "Test1")
#plt.hist(data2['CTE'], bins=50,histtype = "stepfilled",color = 'green',alpha=0.3, label = 'Test2')
#plt.hist(data3['CTE'],bins=50,histtype = "stepfilled",color = 'red',alpha=0.3)

#plt.ylabel('Frequency')


sns.distplot(data1['CTE-inch'],kde=True,bins=14)
sns.distplot(data2['CTE-inch'],kde=True,bins=14)
sns.distplot(data3['CTE-inch'],kde=True,bins=14)



plt.legend(['Test1','Test2','Test3'])
plt.xlabel('Cross Track Error: Inches')
plt.title('(a): Simmulation RF Loss Test')

plt.rcParams['figure.dpi'] = 600