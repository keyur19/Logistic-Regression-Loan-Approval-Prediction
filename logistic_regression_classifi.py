# Logistic Regression Approach (Method) (Algorithm)

# LOGISTIC REGRESSION is the algorithm of CLASSIFICATION not REGRESSION

# linear regression
'''
they approach you to build a model that predicts salary when no of experiance is predicts
it must be learn relation between x and y

help me find a property with bigger gardern area for "X" money 
    answer :- you get "Y" area from this 'X" money
    
    do model takes money in input independent feature and output dependent feature is area
    
    positive linear relationship :- more money bigger property
    
but what about garden ?
    if your house area is small then you have big garden area
    if your house area is bigger then you have small garden area
    
    negative linear relationship :- house area is big then garden area is small'''
    
# but now question is
'''
the property have good neighbourhood ?
will it rain tomorrow or not ?
is the mail spam or not ?'''
# classifier can be built using logistic regression

# classification
'''
dependent variables must be categorical

output have two classification or dichotomous (same like binary two classification yes or not)

could be ultinomial multiple classification
animals :- cat, dog, cow, camel , TIGER so it is 6 classification problem

takes numerical inputs discrete or continuousss'''
# watch this upper line
# you have to do encoding (turn categorical variable into numerical)

# decision tree is a algorithm which can handle categorical variable but we now learn logistic regression

# at the tine of classification model output that model outputs p (probablity) between 0 to 1 not directly classification
# answer 0 or 1
# p (spam) = 0.8  so p (!spam) = 0.2 so we classify as spam

# step-1 :- data collection
# collect all emails that have labeling is performed
'''
means users recipients labels that this mail is not spam or sspam sender '''

# step - 2:- identifying relevant features (feature engineering)
'''
identify words relevant features and completing those words in input

what can be good feature
count of spam words
time of recieving the emails is also feature'''
# independent variable 
'''
count of spam words'''

# you take 200 emails and also feedback is given by user recipient
'''
the classification is spam or legitimate(not spam)'''
# 100 spam and 100 not legitiate
# now order words in descending order most frequently occur words count of words and descend the order
# then we consider top 5 words :- buy get paid guarantee winner unlimited

# steps
'''
if user labelledd spam or not spam then we consider this

then in spam emil the program counts spam words and give that words as input to classification regression model

then model generates p value probablity

so the target is 1 so model may can not generate 1 but target is p is close to 1
######
p value goes to spam 
#####
then p spam = 1 p !spam = 0 we classify that

if mail is legitimate legitimate is given by user

then you count feature wprds and then give it to model

target value is 0 as close as 0

spam as 0 so not spam is 1

what if value is 0.5
it is measure of confidence of the model 
so it is close to 1 so 1 means 0.5 goes to spam but
it is totally optional choice spam or not but in this context better is not spam'''

# label encoding
'''
every label which is categorical value
by see
x(words spam)                   y
7                               1 (spam)
9                               0 (not spam)
2                               0
3                               1''' # if we take feedback in characters but we count words and that COUNT is numerical so we give the 
#  model numerical answer

# but a model generates also numerical value ((((((((p))))))))

# so linear regression comes in a way # input and output both are numerical so use linear regression models

# linear regression output is yhat
# but you can not believe that yhat is equal to P(p)
# because yhat is between -infi to infinity

# so we not use linear regression lonely but
# we have logistic function logistic do -info to infi in the range 0 to 1 and that made p

# Logistic Function :- L / 1 + e power (-k(x-x0)) all in power

# but statisticians give static value x0 = 0 and l = 1 and k = 1 that is called sigmoid function SIGMOID FUNCTION
# so now we can write this
'''
y = 1 / 1 + e power -(x-0)

y = 1 / 1 + e -x

y = 1 / 1 + e / e power x

y = e power x / 1 + e power x''' # this is called sigmoid function (special type of logistic function) it is use
# to convert -infi to +infinity value to convert to 0 to 1

'''
Linear regression    - > sigmoid function     - >  p(0,1)  -> spam or not spam'''

# how to train this model ?
# no parameter need in sigmoid function but linear regression model have parameters so for that we have to train that model

# for finding best line count
'''
least sse   or least sae''' # NO

# why ?
# it is yi - yhat whole square  so yi is actual value

# so output of linear models is compare with training data's actual output ? no because we have in training dataset's
# actual output is 0 and 1 so after output of logistic sigmoid function then we can compare them

# next function is likelihood function that is use to train linear regression part of the logistic regression model
'''
your problem is just to find best line'''

# likelihood function
'''
for each in[put we have each output means predicted value and actual value so

liklihood fn = (1-pxi) * (px2) *(px3) * (1-px4) ]''' # if target value is 0 then 1-x4   and target is 1 then direct x2

# the cost/loss function (compares the model's predictions to the target values)

# so this process is called maximum likelihood estimation (MLE)

# or

# we can  find using gradient decent algorithm

# but we have problem underflow and overflow
'''
underflow :- we multiply 0.1 * 0.2 = 0.02 so after multiply 0.000000000000000000002 then this is underflow computer have limit
to numbers printing and processing'''

# so

'''
we just imply log ( (1-pxi) * (px2) *(px3) * (1-px4) ) so it is (1-pxi) + (px2)''' # you have to take maximum likelihood

# sometimes put - log
'''
- log ( (1-pxi) * (px2) *(px3) * (1-px4) ) so it is -[(1-pxi) + (px2)]''' # but you have to take minimum likelihood

'''
px = e power (b0 + b1 x)   /   1 + e power (b0 + b1 x)

b0 b1 is nothing but mx + c line's equation the predicted value of model yesssssss the predicted value of model'''

# simple
'''
the linear model counts and give log(odds)  or leggit value that fed to regreesion (signoid function) and that odds value 
is can be 1   yes that odds log (odds) odds is answer'''

# x is input using linear we generate log(odds) then feed in signoid then that generates p
# so in scatter plot when intersection happens that point's value is feed to signoid function so that generates p

# probablity vs odds
'''
fisher go 5 times 2 times catch fish 3 times not

probablity = 2 / 5
odds = 2 / 3'''


####
'''
For one one one value of datapoint that libear model generates value that goes to logistic function that counts value between 
0 to 1 and then for that point it is predicted value and actual value that is all good


But
But
But

For finding great line

We count each datapoint each datapoint each datapoint count predicted value and thennnn

Log(multiplication of all) then so that logrule
So
Px1 + px2 + px3 + px4

So it counts the value that is answeer of line

Means -0.24 and -0.68 then -0.24 is good line

Means compare lines diffrently diffrently so when you change line then it goes to very first step linear model changes 
probablity because we change line because we want to find best line value then actual value then each value is goes to log then 
again we find value that is of line'''

########
# SHOULD WE GIVE LOAN OR NOT


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('C:/Users/ABCD/Downloads/bank-additional-full.csv' , sep=';')

print(df.head())

'''
this is binary classificationn yes or no'''

print(df.info())
'''
Data columns (total 21 columns):
 #   Column          Non-Null Count  Dtype
---  ------          --------------  -----
 0   age             41195 non-null  float64
 1   job             41194 non-null  object
 2   marital         41194 non-null  object
 3   education       41194 non-null  object
 4   default         41195 non-null  object
 5   housing         41196 non-null  object
 6   loan            41195 non-null  object
 7   contact         41195 non-null  object
 8   month           41196 non-null  object
 9   day_of_week     41196 non-null  object
 10  duration        41196 non-null  float64
 11  campaign        41196 non-null  float64
 12  pdays           41196 non-null  float64
 13  previous        41196 non-null  float64
 14  poutcome        41194 non-null  object
 15  emp.var.rate    41196 non-null  float64
 16  cons.price.idx  41195 non-null  float64
 17  cons.conf.idx   41196 non-null  float64
 18  euribor3m       41196 non-null  float64
 19  nr.employed     41196 non-null  float64
 20  y               41196 non-null  object
dtypes: float64(10), object(11)
memory usage: 6.6+ MB
None'''

# there are 11 object columns (features)

# THREE types of Encoding is there
'''
1. label encoding     2. ordinal   3. one hot

Ordinal :- it is for order grapde a grade b grade c values
    something called good bad
    
label :- when there is no order you just have to do typescasting you do label encoding typecasting char to int

one hot :- when you have yes and no as a category then this yes will become a separate column and no will become a separate 
column so when yes then that row is 1 of yes column so you can easily perform some actions when that is 1 or 0
so it makes columns of categories and the category's specific column is 1 and further all columns is 0 ata time
it is specifically use in association rules association problem'''

a = df.shape
print(a) # (41199, 21)

print(df.isnull().sum()) # this is method chaining (method inside method inside method)

df.dropna(inplace=True) # inplace = true means making change on original dataset
print(df.isnull().sum().sum())

print(df.duplicated().sum())
# see duplicated values specifically
print(df[df.duplicated()])
'''
25217  39.0       admin.   married    university.degree       no  ...         93.200         -42.0     4.153      5195.8   no
28477  24.0     services    single          high.school       no  ...         93.075         -47.1     1.423      5099.1   no
32516  35.0       admin.   married    university.degree       no  ...         92.893         -46.2     1.313      5099.1   no
36951  45.0       admin.   married    university.degree       no  ...         92.469         -33.6     1.072      5076.2  yes
38281  71.0      retired    single    university.degree       no  ...         92.431         -26.9     0.742      5017.5   no
41194  74.0      retired   married  professional.course       no  ...         94.767         -50.8     1.028      4963.6   no

[13 rows x 21 columns]'''

# 👉 Yes. df.duplicated() checks duplication across ALL columns by default.
# A row is marked duplicate only if all 21 column values are exactly the same as a previous row.
# ✅ duplicated by all 21 columns together

df.drop_duplicates(inplace=True)

# EDA :- related to stats , visualization (compare and get some analysis) pandas (group by some data , get some insight)

########################################################33333333333333

'''
in eda guys
we just pick a column,
plot a graph 
compare the column
and then we get a insights
whatever you get a insight put it in a bullet point means highlight that insight

what job is applicable for what age
education and loan amount'''

#######################################################################


########################################################33333333333333

'''
we follow these steps

take the data

clean the data
    finding null
    finding duplicated
    finding outlier
    removal of outliers

preprocessing
    process our clean data to pass into ml algorithms
        convert data into numbers
        encoding
        standardization / normalization
        feature selection
        feature extraction
'''
########################################################33333333333333

# outlier :- called data distribution analysis

# colist = df.columns

# for x in colist:
#     if df[x].dtype != 'object':
#         fig = plt.boxplot(df[x])
#         plt.show()

# select only numeric columns

# or

# (All numeric columns in one figure)


num_df = df.select_dtypes(exclude='object')

plt.figure(figsize=(14, 6))
plt.boxplot(num_df.values, labels=num_df.columns)
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# we found outliers for many columns but we delete them all ?

# we not remove numerical categrical data
'''

Numerical categorical data is data represented using numbers where the numbers denote categories rather than 
measurable quantities. we not take this columns for boxplot outlier and removar of them


What is Numerical Categorical Data?
Numerical categorical data means:

Data stored as numbers, but the numbers represent categories, not quantities.

So even though the datatype is numeric, it should be treated as categorical, not numerical.

Examples

| Column            | Values  | Meaning                        |
| ----------------- | ------- | ------------------------------ |
| `gender`          | 0, 1    | Male / Female                  |
| `smoker`          | 0, 1    | No / Yes                       |
| `education_level` | 1, 2, 3 | Primary / Secondary / Graduate |
| `region`          | 0, 1, 2 | North / South / West           |

➡️ These numbers do not have mathematical meaning.

True Numerical Data
| Column   | Values       | Meaning     |
| -------- | ------------ | ----------- |
| `age`    | 18, 25, 40   | Quantity    |
| `salary` | 30000, 60000 | Amount      |
| `bmi`    | 22.5, 27.8   | Measurement |

➡️ Arithmetic operations make sense here.


'''


# we take the columns which we want to remove outlier
outcol = ['age' , 'duration', 'cons.conf.idx']

# box is IQR
# lower fence lowerest part of box plot(lower fence to box start is q1) upper fence upperest part

for x in outcol:
    q1 = df[x].quantile(0.25)
    q3 = df[x].quantile(0.75)
    IQR = q3 - q1
    
    lf = q1 - (1.5 * IQR)
    uf = q3 + (1.5 * IQR)
    
    # we keep only those values which between uf and lf
    df = df[(df[x] >= lf) & (df[x] <= uf)]
    

num_df = df.select_dtypes(exclude='object')

plt.figure(figsize=(14, 6))
plt.boxplot(num_df.values, labels=num_df.columns)
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# anything which have relation x with y is linear data in this linear data outlier is much danger(not fit in line)

# where we can use outlier
'''
extreme / critical

risk analysis :- BP(blood pressure) abnormal (extreme value)
anomaly detection'''

catCol = []
for x in df.columns :
    if df[x].dtype == 'object' and x != 'y': # y is a target column
        catCol.append(x)
        
from sklearn.preprocessing import LabelEncoder

# le = LabelEncoder()

# for x in catCol:
#     df[x] = le.fit_transform(df[x])
    

# that's it

# if you want to know which values are changed to numbers means which values are gone and convertt to which vlaue

print('#######')
le = LabelEncoder()
labelmap = {}
for x in catCol:
    df[x] = le.fit_transform(df[x])
    labelmap[x] = dict(zip(le.classes_ , le.transform(le.classes_)))
    
    # zip converts any two values into tuple
    # classes how many classes are there apple banana (values of row)
    # le.transform(le.classes_) gives you info.convert to which value apple to 1 banana to 2
    # dict() mapping tuple. mapping class value to transform value so for maping use dictionary
    print(f'mapped for {x} : {labelmap[x]}')
    
'''
mapped for job : {'admin.': np.int64(0), 'blue-collar': np.int64(1), 'entrepreneur': np.int64(2), 'housemaid': np.int64(3), 'management': np.int64(4), 'retired': np.int64(5), 'self-employed': np.int64(6), 'services': np.int64(7), 'student': np.int64(8), 'technician': np.int64(9), 'unemployed': np.int64(10), 'unknown': np.int64(11)}
mapped for marital : {'divorced': np.int64(0), 'married': np.int64(1), 'single': np.int64(2), 'unknown': np.int64(3)}
mapped for education : {'basic.4y': np.int64(0), 'basic.6y': np.int64(1), 'basic.9y': np.int64(2), 'high.school': np.int64(3), 'illiterate': np.int64(4), 'professional.course': np.int64(5), 'university.degree': np.int64(6), 'unknown': np.int64(7)}
mapped for default : {'no': np.int64(0), 'unknown': np.int64(1), 'yes': np.int64(2)}
mapped for housing : {'no': np.int64(0), 'unknown': np.int64(1), 'yes': np.int64(2)}
mapped for loan : {'no': np.int64(0), 'unknown': np.int64(1), 'yes': np.int64(2)}
mapped for contact : {'cellular': np.int64(0), 'telephone': np.int64(1)}
mapped for month : {'apr': np.int64(0), 'aug': np.int64(1), 'dec': np.int64(2), 'jul': np.int64(3), 'jun': np.int64(4), 'mar': np.int64(5), 'may': np.int64(6), 'nov': np.int64(7), 'oct': np.int64(8), 'sep': np.int64(9)}
mapped for day_of_week : {'fri': np.int64(0), 'mon': np.int64(1), 'thu': np.int64(2), 'tue': np.int64(3), 'wed': np.int64(4)}
mapped for poutcome : {'failure': np.int64(0), 'nonexistent': np.int64(1), 'success': np.int64(2)}
'''

print(df.head())
'''
    age  job  marital  education  default  housing  loan  ...  poutcome  emp.var.rate  cons.price.idx  cons.conf.idx  euribor3m  nr.employed   
y
0  56.0    3        1          0        0        0     0  ...         1           1.1          93.994          -36.4      4.857       5191.0  no
1  57.0    7        1          3        1        0     0  ...         1           1.1          93.994          -36.4      4.857       5191.0  no
2  37.0    7        1          3        0        2     0  ...         1           1.1          93.994          -36.4      4.857       5191.0  no
3  40.0    0        1          1        0        0     0  ...         1           1.1          93.994          -36.4      4.857       5191.0  no
4  56.0    7        1          3        0        0     2  ...         1           1.1          93.994          -36.4      4.857       5191.0  no'''

# split data in x and y 

x= df.drop(columns=['y']) # this is independent features fade to model
y = df['y']   # this is dependent column compare with model prediction       TaRGET COLUMN


from sklearn.model_selection import train_test_split
x_train , x_test , y_train , y_test = train_test_split(x, y, train_size=0.80 , random_state=42) # 42 is good for random

from sklearn.linear_model import LogisticRegression

model = LogisticRegression()

model.fit(x_train , y_train)

# predict the model by testing data

y_pred = model.predict(x_test)

'''
for classification problems our evaulation matrices are
---> confusion matrix
---> classification report
---> Accuracy Score
 '''
 
from sklearn.metrics import confusion_matrix , classification_report , accuracy_score

# when you watch overall performance of your model simply use accuracy_score

print(accuracy_score(y_test , y_pred)) # y_test is a actual answer and a ypred is a predicted answer
# 0.9412000534544969
# accuracy_score is just for classification (logistic regre) not linear regre

# we should never rely on just accuracy scoe


# confusion_matrix() :- truth table

print(confusion_matrix(y_test , y_pred))

'''
[[6819  108]         [[TN  FP]
 [ 332  224]]        [FN  TP]]  6819 and 224 is my true negat and poset
 
|                 | Predicted: NO               | Predicted: YES |
| --------------- | -------------               | -------------- |
| **Actual: NO**  | **TN**                      | **FP (type-1 error**|
| **Actual: YES** | **FN(type-2 error)**        | **TP**         |
'''

# now if you want these all values in one table then classifciaon report

print(classification_report(y_test, y_pred))
