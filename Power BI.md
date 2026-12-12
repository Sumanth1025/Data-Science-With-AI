Power BI:
It is a Microsoft business intelligence tool which is used to clean, transform, load, visualize and analyse the data using some external sources like sql, excel, csv, web sites like web\_straching etc..
It is started in the year 2014.
It is introduced by Microsoft.



Why we use power bi:-
To analyse the data easily
cheap in cost
easy to understand
It is easy to



Components of power bi:-
power query:-
It is used m language for cleaning like removing duplicates, replace the null values, handle the null columns and records, transform, load the data in the power bi.



Power pivot:- It creates the relationship between the table like data module, calculations, easy to understand the data and use DAX(Data Analysis Expressions).



Power view:- It is used to visualize the data, like graphs, trees, tables, filters etc..



Power desktop:- It is used like cleaning transforming, calculating, analysing the data and share the data.





Power bi service:- It is used to publish the reports to the public like users.







## Conditional column: It create a new column based on a condition

desktop --> query --> Add column --> conditional column







Choose column: It is used to select or choose the particular column from the table

\------------------------------------------------------------------------------------------------------------

desktop --> query --> home --> choose column





split columns:

It is used to separate data when itis condined with all the other data in single column.







\-------------------------



### Power pivot:

&#x09;It is used to summarized the data what we have to analyse





DAX:(Data Analysis Expression):

&#x09;It is used to perform calculation data to create some dynamic dashboard.

Here we have two types:

* calculate column:

&#x09;It perform some calculation on columns, The operations perform in row by row.



* measure:-

&#x09;It perform aggregated functions on column. the operation work on columns



&#x09;aggregated Function on measure:-

&#x09;measure:- agg(tablename\[columnname])



aggregated X Functions:-

&#x09;It is the combination of calculate column measure.































### Text Function:

It perform some operations on the data what we have in the table.



Concatenate:- It is used to combined the data in the table into a single value or a single column.

=concatenate(text1,text2)



upper:- it is used to convert the lower case data to upper case data

=upper(text)



Lower:- It is used to convert upper case data to lower case data

=lower(text)



Len:- It is used to calculate the length of the data.

=len(text)xxx



Replace:- It is used to replace the data in the table

=replace(withtext,start\_pos,ens\_pos,new\_text)



Find: It is used to find out the index value of a character

=find(find\_value, withtext, starting\_pos,\[not\_found])



left:- It is used to retrieve the data from the left side with ending position

=left(text, number of position)



right:- It is used to retrieve the data from the right side with ending position

=right(text, number of position)



mid:- It is used to retrieve the data from middle

=mid(text, starting\_pos, ending\_pos)



exact:- It is used to check whether the two text are same or not

=exact(text1,text2)



Substitute:- It is used to substitute to new data with the old data

=substitute(text, old\_text, newtext)



### Date Functions:

Date function core used to retrieve the particulate data of dates like, year,month,days and add, substract, from the related data types.



today(): it is used to retrieve the current date.

=today()



now(): it is used to retrieve the current date with current time

=now()



year(): it is used to retrieve the year what is mentioned in the column.

=year(table\[columnname])



month(): it is used to retrieve the month what is mentioned in the column.

=month(table\[columnname])



day: it is used to retrieve the day what is mentioned in the column.

=day(table\[columnname])



weekday:

=weekday(table\[columnname])



weeknum:

=weeknum(table\[columnname])



Format: Formats are used to retrieve the data in a particular like that what we want to retrieve in the form of number or text format.

=format(table\[columnname],"dd") used to retrieve the dates in numbers way

ex: sumday = 1,monday = 2



=format(table\[columnname],"dddd") used to retrieve the dates in text way

ex: 1 = sumday,2 = monday



=format(table\[columnname],"mmmm") used to retrieve the dates in text way

ex: 1 = January, 2 = February



=format(table\[columnname],"mm") used to retrieve the dates in text way

ex: January = 1, February = 2





=quarter(table\[columnname]) to retrieve the exact in which quarter it is in it



=datediff(date1,date2,day) the difference between number of days in 2 dates.



=datediff(date1,date2,month) the number of months in between the 2 dates.



=datediff(date1,date2,year) the number of years in between the 2 dates.















variable var

return

var and return :- It is used to assign the values and display by using it.



var :- to assign the value

return :- to display the value



filter :-









EDA :-



Exploratory data analysis:-

&#x09;used to analyse the data before execute it for the visualization.



we have 3 types of analysis are there

uni - variant :- to visualize the data using single column



bi - variant :- to visualize the data using 2 columns



multi - variant :- to visualize the data using more than 2 columns





&#x09;					datatypes

&#x09;	numerical								categorical

&#x09;continuous		discrete					ordinal			nominal











\----------------------------------------------------------------------------------08-12-26--------------------------------------------------------------------------------------



### Time Intelligence function:

&#x09;it is used to retrieve the past, present, with this function called total, previous and sameperiodlastyear.

&#x09;we are using the measure to calculate the data.

&#x09;



































































