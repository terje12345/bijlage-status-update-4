#!/usr/bin/env python
# coding: utf-8

# In[59]:


# packages 

import matplotlib.pyplot as plt

import numpy as np

from scipy.optimize import curve_fit as fit

# start parmeters in initialisatie 

labda_l = (538.20)*10**-9

l_0 = 0.094

N = np.array([35,62,86,119,147])

N2 = np.array([17,58,80,110,137])

N3 = np.array([44,53,78,109,136])

DT = np.linspace(5,25,5)

def gemiddelde_meting(N,N2,N3):
    gem_metingen = []
    for i in range(0,len(N)):
        x = (N[i] + N2[i] + N3[i])/3
        gem_metingen.append(x)
    return np.array(gem_metingen)
gem_me = gemiddelde_meting(N,N2,N3)

def Dl(N,labda_l):

    return (N * labda_l)/2

m1 = Dl(N,labda_l)

m2 = Dl(N2,labda_l)

m3 = Dl(N3,labda_l)

def gemiddelde(m1,m2,m3):

    gem = []

    for i in range(0,len(m1)):

        x = (m1[i] + m2[i] + m3[i])/3

        gem.append(x)

    return np.array(gem)

gem_m = gemiddelde(m1,m2,m3)

gemiddelde = sum(gem_m)/len(gem_m)

DL = gem_m
def st_dev(gem_m,m1,m2,m3):

    st_dev = []

    for i in range(0,len(gem_m)):

        x = (((m1[i] - gem_m[i]))**2 + (m2[i] - gem_m[i])**2 + (m3[i] - gem_m[i])**2)/2

        x_1 = x**(1/2)
        st_dev.append(x_1)
    
    
    #het opstellen van het betrouwbaarheids met alpha = 0,05 en t_2,0,05 = 2,353
    y_err = []
    for i in range(0,len(m1)):
        y_e = 2.353 * (st_dev[i]/np.sqrt(3))
        y_err.append(y_e)
    return np.array(y_err)

err = st_dev(gem_m,m1,m2,m3)

#het maken van de fit

def uitzetting(DT,alpha_uit):

    l_0 = 0.094

    return l_0 * alpha_uit * DT

#het plotten van de grafiek

plt.scatter(DT,DL)

plt.xlabel('DT')

plt.ylabel('Dl (m)')

plt.title('DT tegen Dl geplot')

plt.errorbar(DT,DL,err)

plt.grid(True)

# het fitten van de data

popt,pcov = fit(uitzetting,DT,DL,p0 = None)
print('alpha=',popt)
print('sigma_alpha=', np.sqrt(pcov))


# In[ ]:




