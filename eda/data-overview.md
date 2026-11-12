## EDA Explanatory Data Analysis. 

### CICIDS 2017 Dataset

- Dataset includes 5 days network records, With a Label columns that has different category like benign, and 15 attack categories
- Dataset contains total 89 columns along with `Label` columns
- Dataset also shows the Network flow on 5 different days. 
- `Day` columns has been added to the final dataset, which shows the Day of week for each record.


#### Data Overview:
- Dataset has no missing values, and most columns are numerical. 
- Dataset does have some duplicate records, Number around 6000. 
- As per the Data, 

#### - Label Category value count
```
Label                                    Flow Duration count
BENIGN                                    1582561
Portscan                                   159066
DoS Hulk                                   158468
DDoS                                        95144
Infiltration - Portscan                     71767
DoS GoldenEye                                7567
Botnet - Attempted                           4067
FTP-Patator                                  3972
DoS Slowloris                                3859
DoS Slowhttptest - Attempted                 3368
SSH-Patator                                  2961
DoS Slowloris - Attempted                    1847
DoS Slowhttptest                             1740
Web Attack - Brute Force - Attempted         1292
Botnet                                        736
Web Attack - XSS - Attempted                  655
DoS Hulk - Attempted                          581
DoS GoldenEye - Attempted                      80
Web Attack - Brute Force                       73
Infiltration - Attempted                       45
Infiltration                                   36
SSH-Patator - Attempted                        27
Web Attack - XSS                               18
Web Attack - SQL Injection                     13
FTP-Patator - Attempted                        12
Heartbleed                                     11
Web Attack - SQL Injection - Attempted          5

``` 
**Insights** 
    - Huge class imbalance, 


#### - `Flow duration` Box plot insights:


![alt text](image.png)

As per the dataset, we can interpret that median is less than mean of the data, and most the data points are outliers. They seem like outliers, but they can actually values. 


### Potential Outliers
##### - As per the IQR method, number of potential outliers is 2099971. Number of attacks and benign is shown below in the table: 

```
Label
BENIGN                                    1582561
Portscan                                   159066
DoS Hulk                                   158468
DDoS                                        95144
Infiltration - Portscan                     71767
DoS GoldenEye                                7567
Botnet - Attempted                           4067
FTP-Patator                                  3972
DoS Slowloris                                3859
DoS Slowhttptest - Attempted                 3368
SSH-Patator                                  2961
DoS Slowloris - Attempted                    1847
DoS Slowhttptest                             1740
Web Attack - Brute Force - Attempted         1292
Botnet                                        736
Web Attack - XSS - Attempted                  655
DoS Hulk - Attempted                          581
DoS GoldenEye - Attempted                      80
Web Attack - Brute Force                       73
Infiltration - Attempted                       45
Infiltration                                   36
SSH-Patator - Attempted                        27
Web Attack - XSS                               18
Web Attack - SQL Injection                     13
FTP-Patator - Attempted                        12
Heartbleed                                     11
Web Attack - SQL Injection - Attempted          5
Name: count, dtype: int64
```

### Feature Relationship Analysis

#### # Checking the correlation between two feature variables, to check the strength of their relation with other features. Feature Variables , that we are considering:

```
    'Flow Duration',
    'Total Fwd Packet',
    'Total Bwd packets',
    'Total Length of Fwd Packet',
    'Total Length of Bwd Packet',
    'Flow Bytes/s',
    'Flow Packets/s',
    'Packet Length Mean'

```
#### # Insights: `Total Fwd Packet` and `Total Bwd packets` are highly postive correlated to each other. so it is worth removing one of them while training the model. 

#### # Insights: `Total Fwd Packet` and `Total Length of bwd packet` are also highly positive correlated to each other. 

#### # Insights: `Flow Packets` and `Flow bytes` have weak postive correlation. 