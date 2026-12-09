"""
Percentiles, quantiles, IQR, MAD, probability, and probability theorems.

perecntile:
-X----->x1,x2,x3,x4--------------x100
 percetile-->divide a data into 100 parts

 sort all the data in asecnding order

  x1,x2,x3,x4-------------------x100

  50th perecentile---->5oth value in teh sorted data
                   --->median

  75th percentile----->75th value in the sorted data

  95th percentile---->95th value in the sorted data

  5oth percentile=50-->teher are 50% of values in data which
  are lesser than this value.
  25th percentile=x

 ex:
     company xyz -->SDE --->website--->
	   response time

	   percentile          response time
	     50th                 200ms
		 90th                 300ms
		 95th                 400ms --->threshold


amazon --->

deilivery time=[3,2,2.5------------]10k sipments
    95prcentile --->4 days
    5 percentile --->5
	data scientist--->5%

Qunatile--->
   we are divding a data into four parts

   25th percentile--->1st quantile
   50th perecentile-->2nd quantile
   75th percentile --->3rd quantile
   100th percentie---->4 quantile

   np.percentile(data,25)
   np.percentile(data,95)

 IQR----->Inter quartile range

	IQR=75th percentile - 25th percentile
	we can say that 50% of a values are lies in this
	range.

median absolute deviation (MAD):

  x1,x2,x3,-----median-----x8,x9----

  deviation-->|median-xi|

  v1=|median-x1|
  v2=|median-x2|
  v3=|median-x3|


  vn

  median(v1,v2,v3,v4----------vn )-->MAD


  MAD=median|median(x)-xi|

  mean------>sd
  median---->mad

probability:
-Experiment: Tosssing a coin
-Event:getting head/tail

P(E)=no of favouarable outcomes/total number of outcomes.
condition for probability:
1.event shoulde be unbiased
2.event should be multually exclusive.

sample space:set of all the possible outcomes.
tossing a coin twice
ss={HH,HT,TH,TT} --->|ss|=4

0<=P<=1

1.sure event:the event which definately going to happen.
 P(E)=1

2.Imposssible event:event which is never going to happen
  P(E)=0

3.Indpenedent events:
-happening of one event will not impact the other event
  ex:tossing a coin twice what is the probability of getting
  both head
     {HH,HT,TH,TT}

	event 1-->toss 1-->head1--1/2
	event 2-->toss 2-->head2-->1/2
	P(event1 and event2)=P(event1)*P(event2)
	                    =1/2*1/2
						=1/4
ex:
    Let D1 be the value rolled on dice 1.
	Let D2 be the value rolled on dice 2.
rolling a dice:D1 and D2
ss=36
P(D1=2)=6/36

what is the P(D1=2) such that D1+D2<=5

P(D1=2|D1+D2<=5)-->conditional probability

P(A|B)--->what is the probability of A if B is already happened
P(B|A)--->

P(D1+D2<=5)=10/36

P(D1|D1+D2<=5)=3/10

P(A|B)=P(A and B)/P(B)  if P(B)!=0
P(B|A)=P(B and A)/P(A)  if P(A)!=0

let A and B are indepenedent event
P(A|B)=P(A)
P(B|A)=P(B)

P(A|B)=P(A and B)/P(B)

P(A and B) =P(A)*P(B) ---(1) when A and B are indepenedent

P(A|B)=P(A)*P(B)/P(B) =P(A)

let A and B are Mutually exclusive
P(A and B)=0
P(A|B)=0

addition therom:

P(A or B)=P(A)+P(B)-P(A and B)
what is the probability of A or B but not both

let A and B are indpenedent event

P(A or B)=P(A)+P(B)-P(A)*P(B)


let A and B are Mutually exclusive

P(A or B)=P(A)+P(B)

### 16th OCT 2026

expriment:
event:
P(E)=no favourable outcomes/total no of outcomes
 0<=P(E)<=1
1.sure event--->P(E)=0
2.Impossible event-->P(E)=0
3.Indepnedent events--->
   P(A and B)=P(A)*P(B)
4.ME--->
   P(A and B)=0
5.P(A|B)=P(A and B)/P(B)  P(B)!=0

 if A and B are indepndenet events
 P(A|B)=A
 P(B|A)=B
 if A and B are ME
 P(A|B)=0
addition Therom:
P(A or B)=P(A)+P(B)-P(A and B)
if A and B are indepenedent
P(A or B)=P(A)+P(B)-P(A)*P(B)
if A and B are ME
P(A or B)=P(A)+P(B)
Multiplication theorm:
P(A and B)=P(A|B)*P(B)
Q1.A bag contains 4 white 3 red and 2 blue balls,
a ball is drawn at random find the probability of
Event :
a.	the ball drawn is white or red
b.	the ball drawn is white as well as red


a.solution:
  P(white or Red)=P(white)+P(red)-P(white and P(red)
                 =4/9 + 3/9
  P(white and red)=0

Q2.Q2.A fair dice is rolled twice the probability
that an odd numbers
will followed even number is
P(E)*P(O)=1/2*1/2=1/4

Q3. If two fair coins are flipped and at least one
of the outcomes is known to be a head,
what is the probability that both outcomes are heads?

P(A|B)=P(A and B)/P(B)
      =1/4 /3/4 =1/3

Q4.
  P(pass)=0.2
  P(pass and above90)=0.05
  P(above 90|pass)=?
  P(A and B)=P(B and A)

  P(above 90 |pass) =P(above 90 and pass)/P(pass)
                    =P(pass and above 90)/P(pass)
					=0.05/0.2
					=1/4
"""
