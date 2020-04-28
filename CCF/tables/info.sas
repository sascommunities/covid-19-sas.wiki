libname store '/Local_Files/covid-19-sas/CCF';
libname here '/Local_Files/covid-19-sas.wiki/CCF/tables';

ods exclude all;
proc datasets library=store memtype=data;
	contents data=_all_ out=here.contents;
run;
ods exclude none;

proc sort data=here.contents; by libname memname varnum; run;

proc export data=here.contents dbms=csv replace file='/Local_Files/covid-19-sas.wiki/CCF/tables/contents.csv'; run; 