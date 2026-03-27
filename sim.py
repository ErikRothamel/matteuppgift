import random
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


def aktivitet(array, skatt = 0): # Tar bort och delar ut pengar
    summa = 0

    if skatt == 0:
        summa = len(array) - np.count_nonzero(array <= 0) # Beräknar mängden pengar som ska delas ut

        array[array > 0] -= 1 # Subtraherar 1 från alla element i array som är större än 0

    else:
        # summa = len(array) - np.count_nonzero(array <= 0)
        summa += np.sum(array * skatt / 100)
        # array[array > 0] -= 1
        array -= array * skatt / 100
        
    for _ in range(int(summa)):
        array[random.randint(0, len(array)-1)] += 1 # Delar ut pengar slumpmässigt  

    array = np.round(array, 2)
    return array
    

def fördelning_plot(array, delar): # Plottar hur många individer som har en viss mängd pengar i "delar" steg från den som har mest pengar
    hold = np.array([])
    
    steg = np.max(array) / delar # Hade varit bättre om man tar från mest pengar till minst pengar. Då får man ett bättre spann !!! 

    for i in range(delar):
        hold = np.append(hold, np.count_nonzero((array > i * steg) & (array <= (i + 1) * steg)))

    plt.figure(2)
    plt.bar(np.array(range(delar)) + 1, hold)
    plt.xlabel("Andel pengar")
    plt.ylabel("Antal individer")
    plt.title("Fördelning")


def andelar_plot(array): # Plottar hur stor andel av totalen en viss individ har
    hold = np.array([])
    array = np.sort(array)
    
    for i in range(len(array)):
        hold = np.append(hold, array[i]/np.sum(array))
        
    plt.figure(3)
    plt.plot(np.array(range(len(array))) + 1, hold)
    plt.xlabel("Individer")
    plt.ylabel("Andel pengar")
    plt.title("Fördelning")


def fördelning_grupp_andelar_plot(array, delar):
    array = np.sort(array)
    steg = len(array) // delar
    total = np.sum(array)
    
    hold = np.array([])
    
    for i in range(delar):
        grupp_summa = np.sum(array[i * steg: (i + 1) * steg])
        hold = np.append(hold, grupp_summa / total * 100)  
    
    plt.figure(4)
    plt.bar(np.array(range(delar)) + 1, hold) 
    plt.xlabel("Grupp (fattigast till rikast)")
    plt.ylabel("Andel av total (%)")
    plt.title("Fördelning av pengar")
    

def upprepning(array, antal_upprepningar): # Upprepar "aktivitet" ett visst antal gånger
    for i in range(antal_upprepningar):
        array = aktivitet(array)
        print(antal_upprepningar - i)
    return array


def plotta_data(array, fig = 1):
    y = np.sort(array)
    x = range(len(array))
    
    plt.figure(fig, figsize=(2, 2))
    plt.plot(x, y)
    plt.xlabel("Individer")
    plt.ylabel("mängd pengar")
    plt.title("Rådata sorterad")


def normalfördelning_plot(array, fig = 6):
    mu = np.mean(array)
    sigma = np.std(array)

    plt.figure(fig, figsize=(2, 2))

    plt.hist(array, bins=30, density=True, alpha=0.7, label="Simulering")

    x = np.linspace(mu - 4*sigma, mu + 4*sigma, 100)
    plt.plot(x, norm.pdf(x, mu, sigma), label="Normalfördelning")

    plt.xlabel("Mängd pengar")
    plt.ylabel("Sannolikhet")
    plt.title("Fördelning")
    # plt.legend()


main_array = np.full(10000, 500.0) # Skapar arrayer. Första talet är antalet arrayer och andra är startkapitalet. (individer, kapital)

# main_array = upprepning(aktivitet(main_array), 1000)

print(np.sort(main_array))

# fördelning_plot(main_array, 100)
# andelar_plot(main_array)
plotta_data(upprepning(aktivitet(main_array.copy()), 1000), 1)
# plotta_data(upprepning(aktivitet(main_array.copy(), 50), 1000), 2)
# plotta_data(upprepning(aktivitet(main_array.copy(), 100), 1000), 3)
# fördelning_grupp_andelar_plot(main_array, 10)
normalfördelning_plot(upprepning(aktivitet(main_array.copy()), 1000), 2)
# normalfördelning_plot(upprepning(aktivitet(main_array.copy(), 50), 1000), 5)
# normalfördelning_plot(upprepning(aktivitet(main_array.copy(), 100), 1000), 6)
plt.show()