import matplotlib.pyplot as plt
import math
import sys

def mean_fct(r):
    suma = 0
    for i in r:
        suma += i
    return suma/len(r)

def median_fct(r):
    s = sorted(r)
    if(len(s) % 2 == 0):
        middle = int(len(s)/2)
        s1 = s[middle-1]
        s2 = s[middle]
        return (s1 + s2)/2
    else:
        middle = int(len(s)/2)
        return s[middle]

def variance_fct(r):
    mean_val = mean_fct(r)
    variance_array = []
    for i in range(len(r)):
        variance_array.append(0)
    for i in range(len(r)):
        variance_array[i] = r[i] - mean_val
    sq_sum = 0
    for i in variance_array:
        sq_sum += i**2
    return sq_sum/(len(r) - 1)

def stand_dev(r):
    variance = variance_fct(r)
    return math.sqrt(variance)

def min_and_max(r):
    min_value = r[0]
    max_value = r[0]
    for i in r:
        if i > max_value:
            max_value = i
        if i < min_value:
            min_value = i
    return min_value, max_value

def quartile(r):
    q1 = 0
    q2 = 0
    q3 = 0

    r_sorted = sorted(r)
    if(len(r_sorted) % 2 == 0):
        middle = int(len(r_sorted)/2)
        q1_array = r_sorted[:middle]
        q1 = median_fct(q1_array)
        q2 = median_fct(r_sorted)
        q3_array = r_sorted[middle:]
        q3 = median_fct(q3_array)
    else:
        middle = int(len(r_sorted)/2)
        q1_array = r_sorted[:middle]
        q1 = median_fct(q1_array)
        q2 = median_fct(r_sorted)
        q3_array = r_sorted[middle+1:]
        q3 = median_fct(q3_array)

    return q1, q2, q3

def covariance_fct(r1, r2):
    r1_mean = mean_fct(r1)
    r2_mean = mean_fct(r2)
    n = len(r1)
    suma = 0
    for i in range(n):
        x = r1[i] - r1_mean
        y = r2[i] - r2_mean
        suma += x * y
    return suma/(n-1)

def correlation_fct(r1, r2):
    n1 = covariance_fct(r1, r2)
    n2 = stand_dev(r1) * stand_dev(r2)
    return n1 / n2

def fit_fct(r1, r2):  #y = mx + n
    r1_mean = mean_fct(r1)
    r2_mean = mean_fct(r2)
    m1 = sum(r1[i] * (r2[i] - r2_mean) for i in range(len(r1))) 
    m2 = sum(r1[i] * (r1[i] - r1_mean) for i in range(len(r1)))
    m = m1 / m2
    n = r2_mean - m * r1_mean
    return m, n

def poly1d_fct(l, r):
    r2 = []
    for i in r:
        r2.append(l[0]*i + l[1])
    return r2

def plot_fct(r1, r2):
    title_string = 'Correlation between AGE and IQ'
    plt.title(title_string)
    plt.scatter(r1, r2)
    unique_array = []
    for i in r1:
        if i not in unique_array:
            unique_array.append(i)
    plt.plot(unique_array, poly1d_fct(fit_fct(r1, r2), unique_array), color='red')
    plt.xlabel('AGE')
    plt.ylabel('IQ')
    plt.show()

def read_fct(csv_file):
    with open(csv_file,'r') as f:
       data = f.readlines()
       age = [float(data.split(',')[0]) for x in data[1:]]
       sex  = [float(data.split(',')[1]) for x in data[1:]]
       iq = [float(data.split(',')[2]) for x in data[1:]]
       nationality = [float(data.split(',')[3]) for x in data[1:]]
    return age, sex, iq, nationality


def f():
   csv_file = sys.argv[1]
   age = []
   sex = []
   iq = []
   nationality = []
   with open(csv_file,'r') as f:
       data = f.readlines()
       # Each line is split based on commas, and the list of floats are formed 
       for i in range(1, len(data)):
          split_value = data[i].split(',')
          age.append(int(split_value[0]))
          sex.append(int(split_value[1]))
          iq.append(int(split_value[2]))
          split2 = split_value[3].split('\n')
          nationality.append(int(split2[0]))

   print('Choose column')
   col = input()

   file_string = ''
   mean_val = 0
   median_val = 0
   standard_deviation = 0
   minim = 0
   maxim = 0
   q1 = 0
   q2 = 0
   q3 = 0
   covariance = 0
   correlation_coef = 0

   if(col.lower() == 'age'):
      file_string = 'Statistics for AGE \n'
      mean_val = mean_fct(age)
      median_val = median_fct(age)
      standard_deviation = stand_dev(age)
      minim, maxim = min_and_max(age)
      q1, q2, q3 = quartile(age)
   elif(col.lower() == 'sex'):
      file_string = 'Statistics for SEX \n'
      mean_val = mean_fct(sex)
      median_val = median_fct(sex)
      standard_deviation = stand_dev(sex)
      minim, maxim = min_and_max(sex)
      q1, q2, q3 = quartile(sex)
   elif(col.lower() == 'iq'):
      file_string = 'Statistics for IQ \n'
      mean_val = mean_fct(iq)
      median_val = median_fct(iq)
      standard_deviation = stand_dev(iq)
      minim, maxim = min_and_max(iq)
      q1, q2, q3 = quartile(iq)
   elif(col.lower() == 'nationality'):
      file_string = 'Statistics for NATIONALITY \n'
      mean_val = mean_fct(nationality)
      median_val = median_fct(nationality)
      standard_deviation = stand_dev(nationality)
      minim, maxim = min_and_max(nationality)
      q1, q2, q3 = quartile(nationality)
   else:
       file_string = 'No such row available \n'
    
   covariance = covariance_fct(age, iq)
   correlation_coef = correlation_fct(age, iq)

   file_string += 'Mean = ' + str(mean_val) + '\n'
   file_string += 'Median = ' + str(median_val) + '\n'
   file_string += 'Standard deviation = ' + str(standard_deviation) + '\n'
   file_string += 'Minim = ' + str(minim) + '\n'
   file_string += 'Maxim = ' + str(maxim) + '\n'
   file_string += 'Quartiles = (' + str(q1) + ', ' + str(q2) + ', ' + str(q3) + ') \n'
   file_string += 'Covariance between AGE and IQ = ' + str(covariance) + '\n'
   file_string += 'Correlation coefficient between AGE and IQ = ' + str(correlation_coef) + '\n'

   print('\n')
   print(file_string)

   plot_fct(age, iq)

f()
