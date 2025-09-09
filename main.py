#Module name     : universityassessmentgradingsystem.py
#Date created    : 1/11/2022
#Modified by     : Chew Win Nee, Goh Wei Xuan, Koh Qian Wei, Kong En Tong
#Purpose         : To generate template for marks entry
#Imported modules: os ("cls")
#Text Files      : assess.txt, course.txt, login.txt, marksFile.txt, MECHANICS_2022JAN.txt, P.CHEM.txt, P2.L8ASSIGN.txt, studRec.txt

import os
import sys
import datetime as dt

timenow=dt.datetime.now()
hh=timenow.hour
mm=timenow.minute
date=dt.date.today()

dash=("-"*65)
dashLn=("\t%s"%(dash))
eql=("="*65)
eqlLn=("\t%s"%(eql))
ast=("*"*65)
astLn=("\t%s"%(ast))

inOpt=("\tInvalid option, press ENTER to continue") #invalid option

def openFile(fileName):
    lst=[]
    f=open(fileName+".txt","r")
    lines=f.readlines()
    f.close()
    for line in lines:
        tLst=line.strip("\n").split("|")
        lst.append(tLst)
    return lst

def writeFile(fileName,lst): #for CRUD -- update and delete
    f=open(fileName+".txt","w")
    for rec in lst:
        aStr="|".join(rec) + "\n"
        f.write(aStr)
    f.close()

def syncFile(fileName,lst): #for CRUD -- add
    f=open(fileName+".txt","a")
    lst="|".join(lst) + "\n"
    f.write(lst)
    f.close()
    
def stopProg(): #used when opt==<Q> to stop the program
    loop=True
    while loop:
        stopProg=input("\tAre you sure to exit ? ( Y/N ) >> ")
        if stopProg=="y" or stopProg=="Y" :
            print()
            input("\tThanks for using University Assessment Grading System")
            sys.exit()
        elif stopProg=="n" or stopProg=="N":
            loop=False
        else:
            input("\tEither Y or N only, press ENTER to try again")
        

def courseSelc(var): #course selection for assessment maintenance and course maintenance
    loop=True
    while loop:
        os.system("cls")
        courseRec=openFile("course")
        optLst=[]
        print(eqlLn+"\n\t          Course Selection for %s\n"%(var)+eqlLn)
        print("\tCourse  :")
        print()
        for i in range(len(courseRec)):
            print("\t<%s> %s %s"%(i+1,courseRec[i][0],courseRec[i][1])) #print option list, course code, course description
            optLst.append(str(i+1)) #append the available option number
        print()
        print("\t<B> to Back to System Setup Menu")
        print("\t<Q> to Quit")
        print(dashLn)
        opt=input("\tSelect option >> ")
        if opt=="B" or opt=="b":
            status=99  #if back, status&code&description are not important
            courseCode="whatever"
            courseDes="whatever"
            loop=False
            return courseCode, courseDes,status
        elif opt=="Q" or opt=="q":
            stopProg() 
        elif opt in optLst: 
            loop=False
            status=1
            courseCode=courseRec[int(opt)-1][0] #extract course code
            courseDes=courseRec[int(opt)-1][-1] #extract course description
            return courseCode, courseDes,status
        else:
            input(inOpt)
            
def loginMenu():
    nameLst=[]
    pswLst=[]
    login=openFile("login")
    for i in range(len(login)):
        name=login[i][0]
        nameLst.append(name) #extract username
        psw=login[i][1]
        pswLst.append(psw) #extract password
    loop=True
    while loop:
        os.system("cls")
        print()
        print(astLn)
        print("\t|        Welcome to University Assessment Grading System        |") 
        print(astLn)
        print("\t                    ::%s %02d:%02d::"%(date,hh,mm))
        print()
        print("\tLogin here using your username and password")
        print(dashLn)
        name=input("\tUsername  >> ").upper()
        psw=input ("\tPassword  >> ")
        if not name in nameLst:
            print(dashLn)
            input("\tInvalid login, press ENTER to try again")
        elif not psw in pswLst:
            print(dashLn)
            input("\tInvalid login, press ENTER to try again")
        else:
            idx_name=nameLst.index(name) #use index of name and password to check they match or not
            idx_psw=pswLst.index(psw)
            if idx_name==idx_psw:
                print()
                sysCon()
            else:
                print(dashLn)
                input("\tInvalid login, press ENTER to try again")
                
def sysCon():
    print()
    loop=True
    while loop:
        os.system("cls")
        print(eqlLn)
        print("\t                    System Configuration")
        print(eqlLn)
        print("\tEnter <1> to System Setup Menu")
        print("\tEnter <2> to Upload File for Marks")
        print("\tEnter <3> to View Student Results")
        print("\tEnter <B> to Back to the Login Menu")
        print("\tEnter <Q> to Exit")
        print(dashLn)
        opt=input("\tSelect option      >> " )
        if opt=="1": 
            setMenu()
        elif opt=="2":  
            uploadMain()
        elif opt=="3": 
            results()
        elif opt=="b" or opt=="B": #exit loop, back to login menu
            loop=False
        elif opt=="q" or opt=="Q":
            stopProg()
        else:
            input(inOpt)

def setMenu():
    loop=True
    while loop:
        os.system("cls")
        print()
        print(eqlLn)
        print("\t                       System Setup Menu")
        print(eqlLn)
        print("\tEnter <1> to Course Maintainance")
        print("\tEnter <2> to Assessment Maintainance")
        print("\tEnter <3> to Student Maintainance")
        print("\tEnter <B> to Back to the System Configuration")
        print("\tEnter <Q> to Exit")
        print(dashLn)
        opt=input("\tSelect option >> ")
        
        if opt=="1": 
            courseMain()
        elif opt=="2": 
            courseCode,courseDes,status= courseSelc("Assessment Maintenance")#text file used
            if status==1:
                assMain(courseCode,courseDes)
            else:
                loop=True
        elif opt=="3": 
            courseCode,courseDes,status= courseSelc("Student Maintenance")#text file used
            if status==1:
                studMain(courseCode,courseDes)
            else:
                loop=True
        elif opt=="b" or opt=="B" : 
            loop=False
        elif opt=="q" or opt=="Q": 
            stopProg()
        else:
            input(inOpt)


##Course Maintenance##

def displayCourse(courseRec):
    print(eqlLn)
    print("\t                      Courses Maintenance")
    print(eqlLn)
    for line in courseRec:
        print("\t%s   %s"%(line[0],line[1])) #display course code and course description
    print(dashLn)
            
def courseCRUDAdd(courseRec):
    loop=True
    step=1
    courseAddLst=[]
    while loop:
        os.system("cls")
        if step==1:
            print(astLn)
            print("                                     ADD")
            displayCourse(courseRec)
            code=input("\tCourse Code    <Q>uit >> ").upper()
            if code=="Q":
                loop=False
            elif len (code)!=8:   #total length is 8
                input("\tError with the length of Course Code entered, press ENTER to continue")
            elif not (code[-4:]).isdigit():             #last 4 digit is number
                input("\tError with Course Code entered, press ENTER to continue")
            else:
                if code in [x[0] for x in courseRec]:   #Avoid duplicate
                    input("\tCourse Exist! No duplicate allowed, press ENTER to continue")
                else:
                    step+=1
        if step==2:
            codeDesc=input("\tCourse Desc    <Q>uit> >> ").upper()
            if codeDesc=="Q":
                step==99
            else:
                step+=1    
        if step==3:
            courseAddLst.append(code)
            courseAddLst.append(codeDesc)
            syncFile("course",courseAddLst)
            input("\tRecord ADDED, press ENTER to continue")
            step=99
            
        if step==99:
            loop=False
            
def courseCRUDUpd(courseRec):
    loop=True
    while loop:
        os.system("cls")
        print(astLn)
        print("                                     UPDATE")
        displayCourse(courseRec)
        code=input("\tCourse Code                  <Q>uit >> ").upper()
        if code=="Q":
            loop=False
        elif code not in [x[0] for x in courseRec]:
            input("\tCourse doesn't Exist!, press ENTER to continue")
        else:
            for i in range(len(courseRec)):
                if courseRec[i][0]==code:
                    idx=i
                else:
                    loop=True
            print(dashLn)
            print("\tEnter <1> to update course code ")
            print("\tEnter <2> to update course description ")
            print(dashLn) 
            opt=input("\tSelect Option                <Q>uit >> ")
            if opt=="1":
                code_new=input("\tEnter new course code        <Q>uit >> ").upper()
                if len(code_new)!=8:
                    input("\tError with the length of Course Code entered, press ENTER to continue")
                elif not (code_new[-4:]).isdigit():
                    input("\tError with Course Code entered, press ENTER to continue")
                elif opt=="Q" or opt=="q":
                    step==99
                else:
                    courseRec[idx][0]=code_new
                    writeFile("course",courseRec)
            elif opt=="2":
                desc_new=input("\tEnter new course description <Q>uit >> ").upper()
                courseRec[idx][-1]=desc_new
                writeFile("course",courseRec)
                input("\tRecord UPDATED, press ENTER to continue")
            elif opt=="Q" or opt=="q":
                loop=False
            else:
                input(inOpt)
                     
def courseCRUDDel(courseRec):
    loop=True
    step=1
    while loop:
        os.system("cls")
        if step==1:
            print(astLn)
            print("                                  DELETE")
            displayCourse(courseRec)
            course=input("\tCourse Code to Delete    <Q>uit >> ").upper()
            if course=="Q" or course=="q":
                step=99
            else:
                if course not in [x[0] for x in courseRec]:
                    input("\tCourse doesn't Exist!, press ENTER to continue")
                else:
                    step +=1
        if step==2:
            delCfm=input("\tPress ENTER to confirm deleting the data \n\tREMINDER: This action cannot be undo  <Q>uit >> ")
            if delCfm.upper()=="Q":
                step=1
            else:
                for x in courseRec:
                    if x[0]==course:
                        courseRec.remove(x)
                writeFile("course",courseRec)
                input("\tRecord DELETED, press ENTER to continue")
            step=1
        if step==99:
            loop=False

    
def courseMain():
    loop=True
    while loop:
        os.system("cls")
        courseRec=openFile("course")
        displayCourse(courseRec)
        print("\tEnter <1> to Add Course")
        print("\tEnter <2> to Update Course")
        print("\tEnter <3> to Delete Course")
        print("\tEnter <B> to Back to System Setup Menu")
        print("\tEnter <Q> to Quit")
        print(dashLn)
        opt=input("\tSelect option  >> ").upper()
        if opt=="1":
            courseRec=courseCRUDAdd(courseRec)
        elif opt=="2":
            courseRec=courseCRUDUpd(courseRec)
        elif opt=="3":
            courseRec=courseCRUDDel(courseRec)
        elif opt=="B" or opt=="b":
            loop=False
        elif opt=="Q" or opt=="q":
            stopProg()
        else:
            input(inOpt)

##Assessment Maintenance##

def isfloat(num): #check float
    try:
        float(num)
        return True
    except ValueError:
        return False


def displayAss(courseCode,courseDes):
    assRec=openFile("assess") #assRec means assessment record
    
    print(eqlLn)
    print("\tCourse Assessment Type Maintenance")
    print("\t%s (%s)"%(courseCode,courseDes))
    print(eqlLn)
    print("\tAssessment Type      Marks           Weightage") 
    recLst=[]
    for i in range(len(assRec)): #to extract all assessment type of a course
        if assRec[i][0]==courseCode:
            recLst.append(assRec[i])
    for i in range (len(recLst)): #to extract each assessment type of a course
        assessment=recLst[i][1]
        marks=recLst[i][2]
        weightage=recLst[i][3]
        print("\t%-20s%05s%20s"%(assessment,marks,weightage))

    return assRec
    
def assessmentCRUDAdd(courseCode,courseDes,assRec): 
    loop=True
    while loop:
        os.system("cls")
        print(astLn)
        print("\t                       ADD")
        displayAss(courseCode,courseDes)
        assAddLst=[]
        step=1
        if step==1:
            print(dashLn)
            assType=      input("\tEnter assessment type to add  <Q>uit >> ").upper()
            if assType=="Q" or assType=="q":
                loop=False
            elif assType in [x[1] for x in assRec]: #check whether assType exist 
                input("\tAssessment Type exist, No duplicated allow, press ENTER to continue")
            elif len(assType)!=2:
                input(inOpt)
            else:
                step+=1
        if step==2:
            assMarks=     input("\tEnter assessment marks        <Q>uit >> ")
            if assMarks=="Q" or assMarks=="q":     
                loop=False
            elif not assMarks.isdigit(): #check digit
                input("\tInvalid marks, marks must be integer, press ENTER to continue")
            elif not 0<=int(assMarks)<=100:
                input("\tInvalid marks range, marks must between 0 to 100,press ENTER to continue")
            else:
                step+=1
        if step==3:
            assWeightage= input("\tEnter assessment weightage    <Q>uit >> ")
            if assWeightage=="Q" or assWeightage=="q":
                loop=False
            elif wgt_chg!=4: #only allow eg. 0.80  
                input("\tInvalid weightage, weightage must in X.XX format, press ENTER to continue")
            elif not isfloat(assWeightage): #check is the number is a float number
                input("\tInvalid weightage, weightage must be float, press ENTER to fontinue")
            elif not 0<float(assWeightage)<1: 
                input("\tInvalid weightage range, weightage must between 0 to 1, press ENTER to fontinue")
            else:
                step+=1
        if step==4:
            assAddLst.append(courseCode) #append all the element (course code, assessment type, marks and weightage) to the list
            assAddLst.append(assType)
            assAddLst.append(assMarks)
            assAddLst.append(assWeightage)
            syncFile("assess",assAddLst) #append into the file
            input("\tRecord ADDED, press ENTER to continue")
            loop=False
            
def assessmentCRUDUpd(courseCode,courseDes,assRec):
    loop=True
    step=1
    while loop:
        os.system("cls")
        if step==1:
            print(astLn)
            print("\t                              UPDATE")
            displayAss(courseCode,courseDes)
            print(dashLn)
            assType=input("\tEnter assessment type to update <Q>uit >> ").upper()
            if assType=="Q":
                loop=False
            elif assType in [x[1] for x in assRec]: #continue only assessment type exist
                step+=1
            else:
                input("\tAssessment type does not exist, press ENTER to continue")
        if step==2:
            i=0
            while i < len(assRec):
                if assRec[i][1]==assType: #if match
                    print(dashLn)
                    print("\tEnter <1> to update assessment type")
                    print("\tEnter <2> to update marks")
                    print("\tEnter <3> to update weightage")
                    print(dashLn)
                    opt=input("\tSelect option        <Q>uit >> ")
                    if opt=="q" or opt=="Q":
                        i=len(assRec)
                        step-=1
                    elif opt=="1":
                        assType_chg=input("\tEnter assessment type to replace  <Q>uit >> ")
                        if assType_chg=="Q" or assType_chg=="q":
                            i=len(assRec)
                            step-=1
                        elif len(assType_chg)!=2:
                            input("\tInvalid assessment type, press ENTER to continue")
                        elif assType_chg in [x[1] for x in assRec]: #no same assessment type allowed
                            input("\tAssessment Type Exist ! No duplicate allowed, press ENTER to continue")
                        else:
                            assRec[i][1]=assType_chg.upper()
                            writeFile("assess",assRec)
                            i=len(assRec)
                            step=1  
                    elif opt=="2":
                        marks_chg=input("\tEnter marks to replace  <Q>uit >> ") 
                        if marks_chg=="Q" or marks_chg=="q":
                            i=len(assRec)
                            step-=1
                        elif not marks_chg.isdigit():
                            input("\tInvalid marks, marks must be digit, press ENTER to continue")
                        elif not 0<=int(marks_chg)<=100:
                            input("\tInvalid marks range, marks must between 0 to 100, press ENTER to continue")
                        else:
                            assRec[i][2]=marks_chg
                            writeFile("assess",assRec)
                            i=len(assRec)
                            step=1
                    elif opt=="3":
                        wgt_chg=input("\tEnter weightage to replace <Q>uit >> ")
                        if wgt_chg=="Q" or wgt_chg=="q":
                            i=len(assRec)
                            step-=1
                        elif wgt_chg!=4: #eg. 0.07
                            input("\tInvalid weightage, weightage must in X.XX format, press ENTER to continue")
                        elif not isfloat(wgt_chg):
                            input("\tInvalid weightage, weightage must be float number, press ENTER to continue")
                        elif not 0<float(wgt_chg)<1:
                            input("\tInvalid weightage range, weightage must between 0 to 1, press ENTER to continue")
                        else:
                            assRec[i][3]=wgt_chg
                            writeFile("assess",assRec)
                            i=len(assRec)
                            step=1
                    else: #if opt not equals to 1,2 and 3
                        step==99
                else:
                    i+=1
        else:
            loop=False
            
def assessmentCRUDDel(courseCode,courseDes,assRec): 
    loop=True
    while loop:
        os.system("cls")
        assDelLst=[]
        step=1
        if step==1:
            print(astLn)
            print("\t                     DELETE")
            displayAss(courseCode,courseDes)
            print(dashLn)
            type_del=input("\tEnter assessment type to delete  <Q>uit >> ").upper()
            if type_del=="Q" or type_del=="q":
                step=99
            elif not type_del in [x[1] for x in assRec]:
                input("\tAssesssment type entered does not exist, press ENTER to continue")
            else:
                step+=1
        if step==2:
            print()
            delCfm=input("\tPress ENTER to confirm deleting the data \n\tREMINDER: This action cannot be undo  <Q>uit >> ")
            if delCfm.upper()=="Q":
                loop=True
            else:
                for x in assRec:
                    if x[1]==type_del: 
                        assRec.remove(x)
                writeFile("assess",assRec) #write the lst into the file
                print("\tRecord DELETED")
                input("\tpress ENTER to continue")
                step==99
        else:
            loop=False

def assMain(courseCode,courseDes): 
    loop=True
    while loop:
        os.system("cls")
        assRec=displayAss(courseCode,courseDes) #assessment record from displayAss()
        print(dashLn)
        print("\tEnter <1> to Add Assessment Type")
        print("\tEnter <2> to Update Assessment Type")
        print("\tEnter <3> to Delete Assessment Type")
        print("\tEnter <4> to the Student Maintenance for this course")
        print("\tEnter <B> to Back to the System Setup Menu")
        print("\tEnter <Q> to Quit")
        print(dashLn)
        opt=input("\tSelect option  >> ")
        if opt=="1": #to add 
            assessmentCRUDAdd(courseCode,courseDes,assRec)
        elif opt=="2": #to update
            assessmentCRUDUpd(courseCode,courseDes,assRec)
        elif opt=="3": #to delete
            assessmentCRUDDel(courseCode,courseDes,assRec)
        elif opt=="4":
            loop=False
            studMain(courseCode,courseDes)
        elif opt=="B" or opt=="b":
            loop=False
        elif opt=="Q" or opt=="q":
            stopProg()
        else:
            input(inOpt)

##Student Maintenance##

def displayStud(courseCode,courseDes):
    studRec=openFile("studRec")
    print(eqlLn)
    print("\tStudent Maintenance")
    print("\t%s (%s)"%(courseCode,courseDes))
    print(eqlLn)
    print("\tStudent ID         Student Name")
    recLst=[]
    for i in range(len(studRec)): #extract all students data of course
        if studRec[i][0]==courseCode:
            recLst.append(studRec[i])

    for i in range(len(recLst)):  #extract each student name and id 
        print("\t%-15s    %-20s"%(recLst[i][1],recLst[i][2]))

    return recLst

def studCRUDAdd(courseCode,courseDes,studRec):
    loop=True
    step=1
    while loop:
        os.system("cls")
        print(astLn)
        print("\t                             ADD")
        studAddLst=[]
        if step==1:     
            displayStud(courseCode,courseDes)
            print(dashLn)
            studID=input("\tEnter Student ID to ADD <Q>uit>> ").upper()
            if studID=="Q" or studID=="q":
                step=99
            elif not studID.isdigit():   #check digit
                input("\tError with studID entered, press ENTER to continue")
            elif not len(studID)==7:     #check student ID length
                input("\tError with the length of your input, press ENTER to continue")
            elif studID in [x[1] for x in studRec]:  #Avoid duplicate
                input("\tStudent Exist! No duplicate allowed, press ENTER to continue")
            else:
                step +=1      
        if step==2:
            studName=input("\tStudent Name            <Q>uit >> ")
            if studName=="Q" or studName=="q":
                step=99
            else:
                step +=1 
        if step==3:
            studAddLst.append(courseCode)
            studAddLst.append(studID)
            studAddLst.append(studName)
            syncFile("studRec",studAddLst)
            input("\tRecord ADDED, press ENTER to continue")
            step=99
        if step==99:
            loop=False

def studCRUDUpd(courseCode,courseDes,studRec):
    loop=True
    step=1
    while loop:
        os.system("cls")
        if step==1:
            print()
            print(astLn)
            print("\t                            UPDATE")
            displayStud(courseCode,courseDes)
            print(dashLn)
            studID=input("\tEnter Student ID          <Q>uit >> ")
            if studID=="Q" or studID =="q":
                step=99
            elif studID not in [x[1] for x in studRec]:   #continue only studID exist
                input("\tStudent doesn't exist, press ENTER to continue")
            else:
                step +=1

        if step==2:
            i = 0
            option = "Q"
            while i < len(studRec):
                if studRec[i][1]==studID: # If match
                    print(dashLn)
                    print("\tEnter <1> to change Student ID")
                    print("\tEnter <2> to change Student Name")
                    print("\tEnter <3> to change both")
                    print(dashLn)
                    option=input("\tSelect option             <Q>uit >> ")
                    if option == "1":  
                        print(dashLn)
                        newStudID=input("\tEnter new student ID <Q>uit >> ")
                        if newStudID=="Q" or newStudID=="q":
                            i=len(studRec)
                            step=1
                        elif not newStudID.isdigit():   #check studID
                            input("\tError with student ID entered, press ENTER to continue")
                        elif not len(newStudID)==7:   #check student ID length 
                            input("\tError with the length of your input, press ENTER to continue")
                        elif newStudID in [x[1] for x in studRec]:   
                            input("\tStudent Exist! No duplicate allowed, press ENTER to continue")
                        else:
                            studRec[i][1]=newStudID    
                            writeFile("studRec",studRec)
                            i=len(studRec)
                            step=1

                    elif option == "2":
                        print(dashLn)
                        newstudName=input("\tEnter new student name     <Q>uit  >> ")
                        if newstudName=="Q" or newstudName=="q":
                            i=len(studRec)
                            step=1
                        elif newstudName.isdigit():
                            input("\tError with student name entered, press ENTER to continue")
                        else:
                            studRec[i][2]=newstudName
                            writeFile("studRec",studRec)
                            i=len(studRec)
                            step=1
                    
                    elif option == "3":
                        print(dashLn)
                        newStudID=input("\tEnter new student ID  <Q>uit  >> ")
                        if newStudID=="Q" or newStudID=="q":
                            i=len(studRec)
                            step=1
                        elif not newStudID.isdigit():
                            input("\tError with student ID entered, press ENTER to continue")
                        elif not len(newStudID)==7:
                            input("\tError with the length of your input, press ENTER to continue")
                        elif newStudID in [x[1] for x in studRec]:
                            input("\tStudent Exist! No duplicate allowed, press ENTER to continue")
                        else:
                            newstudName=input("\tEnter new student name  <Q>uit  >> ")
                            if newstudName.isdigit():
                                input("\tError with student name entered, press ENTER to continue")
                            else:
                                studRec[i][1]=newStudID
                                studRec[i][2]=newstudName
                                writeFile("studRec",studRec)
                                i=len(studRec)
                                step=1
                    elif option=="Q" or option=="q":
                        i=len(studRec)
                        step=1
                    else:  
                        input(inOpt)
                else:
                    i+=1
            
        if step==99:
            loop=False

    print()

def studCRUDDel(courseCode,courseDes,studRec):
    loop=True
    step=1
    while loop:
        os.system("cls")   
        print(astLn)
        print("\t                            DELETE")
        studDelLst=[]
        if step==1:
            displayStud(courseCode,courseDes)
            print(dashLn)
            studID=input("\tEnter Student ID    <Q>uit >> ")
            if studID=="Q" or studID=="q":
                loop=False
            elif not studID in [x[1] for x in studRec]: 
                input("\tStudent ID entered does not exist, press ENTER to continue")
            else:
                step +=1

        if step==2:
            print(dashLn)
            delCfm=input("\tPress ENTER to confirm deleting the data\n\tREMINDER: This action cannot be undone <Q>uit >> ").upper()
            if delCfm=="Q":
                step=1
            else:
                for x in studRec:
                    if x[1]==studID:
                        studRec.remove(x)  # changed accordingly
                writeFile("studRec",studRec)
                print("\tRecord DELETED")
                input("\tPress ENTER to continue")
                loop=False
         

def studMain(courseCode,courseDes):
    loop=True   
    while loop:
        os.system("cls")
        studRec=displayStud(courseCode,courseDes)
        print(dashLn)
        print("\tEnter <1> to Add Student")
        print("\tEnter <2> to Update Student")
        print("\tEnter <3> to Delete Student")
        print("\tEnter <B> to Back to the System Setup Menu")
        print("\tEnter <Q> to Exit")
        print(dashLn)
        opt=input("\tSelect option      >> ")
        if opt=="1":
            studCRUDAdd(courseCode,courseDes,studRec)
        elif opt=="2":
            studCRUDUpd(courseCode,courseDes,studRec)
        elif opt=="3":
            studCRUDDel(courseCode,courseDes,studRec)
        elif opt=="B" or opt=="b":
            loop=False
        elif opt=="Q" or opt=="q":
            stopProg()
        else:
            input(inOpt)

##Upload File for Marks##
def uploadMain():
    cAssess=openFile("assess")
    sCourse=openFile("studRec")
    courses=openFile("course")
    
    loop=True
    step=1
    while loop:
        os.system("cls")
        print(eqlLn)
        print("\t                    Upload File for Marks")
        print(eqlLn)
        if step==1:
            print("\tEnter <B> to back to the System Configuration Menu")
            print("\tEnter <Q> to Exit")
            print(dashLn)
            fileName=input("\tEnter for template name to generate a mark text file >> ").upper()
            if fileName.upper()=="B":
                step=99
            elif fileName.upper()=="Q":
                stopProg()
            elif len(fileName) !=0:
                step +=1
            else:
                print("Error in file name")
        if step==2:
            optLst=[]
            print(dashLn)
            print("\tSelect a course for marks in text file :")
            print()
            for i in range(len(courses)):
                print("\t<%d> %-10s %s"%(i+1,courses[i][0],courses[i][1]))
                optLst.append(str(i+1))
            print()
            print("\tEnter <B> to back to the System Configuration Menu")
            print("\tEnter <Q> to Exit")
            print(dashLn)
            opt=input("\tSelect option >> ").upper()
            if opt =="B":
                step=99
            elif opt =="Q":
                stopProg()     
            elif opt not in optLst:
                input(inOpt)
                step=2
            else:
                step+=1
        if step==3:
            cCode=courses[int(opt)-1][0]
            cDesc=courses[int(opt)-1][1]
            wLst=[]
            fw=open(fileName+".txt","w")
            wLst.append(cCode)
            wLst.append("Student Name        ")
            for ele in cAssess:
                if ele[0]==cCode:
                    wLst.append("%s(%s/%s)"%(ele[1],ele[2],ele[3]))
            wStr=", ".join(wLst)+"\n"
            fw.write(wStr)
            fw.write("-"*60+"\n")
            aLen=sum([1 for x in cAssess if x[0]==cCode])
            wStr=""
            for ele in sCourse: 
                #print(ele)
                if ele[0]==cCode:
                    wStr +=ele[1]+" ,"+"%-20s"%(ele[2])+"      ,"*aLen +"\n"
            fw.write(wStr)
            fw.close() #generate file

            genFile=[] #to record all the file names
            genFile.append(cCode)
            genFile.append(fileName)
            genFile.append(cDesc)
            genFileLst=syncFile("marksFile",genFile)
                        
            print("\tFile sucessfully GENERATED")
            input("\tPress ENTER to back to the System Configuration Menu")
            step=1
        if step==99:
            loop=False

##Student Results##
def openFile2(fileName): #to open file
    lst=[]
    f=open(fileName+".txt","r")
    lines=f.readlines()
    f.close()
    for line in lines:
        rec=line.strip("\n").split(",")
        lst.append(rec)
    return lst
    
def getMarks(fileName,crsCode): #to calculate final mark
    lst2=openFile2(fileName)
    assRec=openFile("assess")
    wgtLst=[]
    ptsLst=[]
    markLst=[]
    for i in range(len(assRec)):
        if assRec[i][0]==crsCode:
            wgtLst.append(assRec[i][-1]) #extract weightages for each assessment type of a particular course
            ptsLst.append(assRec[i][-2]) #extract total marks for each assessment type of a particular course
    for j in range(2,len(lst2)):
        mark1=((float(lst2[j][2]))/(int(ptsLst[0])))*(float(wgtLst[0]))*100
        mark2=((float(lst2[j][3]))/(int(ptsLst[1])))*(float(wgtLst[1]))*100
        mark3=((float(lst2[j][4]))/(int(ptsLst[2])))*(float(wgtLst[2]))*100
        mark4=((float(lst2[j][5]))/(int(ptsLst[3])))*(float(wgtLst[3]))*100
        markLst.append([lst2[j][0],(mark1+mark2+mark3+mark4)]) #append the total marks for students
    return markLst

def displayRec(crsCode,crsDesc,fileName): #get grade gpa and mark
    os.system("cls") #to clear the screen
    lst=openFile2(fileName)
    markLst=getMarks(fileName,crsCode)
    gradeLst=["F","F","F","F","F","F","F","F","F","F","C","C+","B-","B","B+","A-","A","A","A+","A+","A+"]
    gpaLst=[0,0,0,0,0,0,0,0,0,0,2,2.33,2.67,3,3.33,3.67,4,4,4,4,4]
    newRec=[]
    print(eqlLn)
    print("\t%s   %s"%(crsCode,crsDesc)) #display course code and course description forselected course
    print(eqlLn)
    print("\tStudent ID   Name                      Mark    Grade    GPA\n"+dashLn)
    for x in range(len(markLst)): 
        idx=int(round(markLst[x][1])//5)
        grade=gradeLst[idx]
        gpa=gpaLst[idx]
        studID=lst[x+2][0]
        name=lst[x+2][1]
        newMark=markLst[x][1]
        newRec.append([studID,name,str(newMark),grade,gpa])
        print("\t%s  %-20s %12d      %-2s    %.2f"%(lst[x+2][0],lst[x+2][1],round(markLst[x][1]),grade,gpa)) #display student id,name,mark,grade&gpa of the selected subject 
    return newRec        

def resultSort(crsCode,crsDesc,newRec): #to sort results by id,name,marks(high to low)or marks(low to high)
    loop=True
    while loop:
        print(dashLn)
        print("\t<1> Sort by name(alphabetical order)\n\t<2> Sort by marks(high to low)\n\t<3> Sort by marks(low to high)\n\t<4> Sort by student ID")
        print()
        print("\tEnter <B> to back to the Upload File Menu")
        print("\tEnter <Q> to Exit")
        print(dashLn)
        opt=input("\tSelect option  >> ").upper()
        if not opt in ["1","2","3","4","B","Q"]:
            input(inOpt)
            loop=False
        elif opt=="B" or opt=="b":
            loop=False
        elif opt=="Q" or opt=="q":
            stopProg()
        else:
            os.system("cls")
            if opt=="1":
                record=[[x[1],x[0],x[2],x[3],x[4]] for x in newRec] #name(alphabetical order)
                record.sort()
                print(eqlLn)
                print("\t%s   %s"%(crsCode,crsDesc))
                print(eqlLn)
                print("\tSorted Results -----> Name (Alphabetical Order)\n"+astLn) 
                print("\tStudent ID   Name                      Mark    Grade  GPA\n"+dashLn)
                for i in range(len(newRec)):  
                    print("\t%s  %-20s %12d      %-2s    %.2f"%(record[i][1],record[i][0],round(float(record[i][2])),record[i][3],record[i][4]))   
            elif opt=="2":
                record=[[x[2],x[0],x[1],x[3],x[4]] for x in newRec] #marks(high-low)
                record.sort(reverse=True)
                print(eqlLn)
                print("\t%s   %s"%(crsCode,crsDesc))
                print(eqlLn)
                print("\tSorted Results -----> Marks (High to Low)\n"+astLn)
                print("\tStudent ID   Name                    Mark    Grade  GPA\n"+dashLn)
                for i in range(len(newRec)):  
                    print("\t%s  %-20s    %12d    %-2s    %.2f"%(record[i][1],record[i][2],round(float(record[i][0])),record[i][3],record[i][4]))
            elif opt=="3":
                record=[[x[2],x[0],x[1],x[3],x[4]] for x in newRec] #marks(low-high)
                record.sort()
                print(eqlLn)
                print("\t%s   %s"%(crsCode,crsDesc))
                print(eqlLn)
                print("\tSorted Results -----> Marks (Low to High)\n"+astLn)
                print("\tStudent ID   Name                    Mark    Grade  GPA\n"+dashLn)
                for i in range(len(newRec)):  
                    print("\t%s  %-20s   %12d     %-2s    %.2f"%(record[i][1],record[i][2],round(float(record[i][0])),record[i][3],record[i][4]))
            else:
                record=[[x[0],x[1],x[2],x[3],x[4]] for x in newRec] #ascending student ID 
                record.sort()
                print(eqlLn)
                print("\t%s   %s"%(crsCode,crsDesc))
                print(eqlLn)
                print("\tSorted Results -----> Student ID (Ascending Order)\n"+astLn)
                print("\tStudent ID   Name                    Mark    Grade  GPA\n"+dashLn)
                for i in range(len(newRec)):  
                    print("\t%s  %-20s %12d      %-2s    %.2f"%(record[i][0],record[i][1],round(float(record[i][2])),record[i][3],record[i][4]))
    
def results():
    loop=True
    while loop:
        os.system("cls") #to clear the screen
        fileNameLst=openFile("marksFile")
        optLst=[]
        print(eqlLn)
        print("\t                        Student Results")
        print(eqlLn)
        print("\tSelect a marks file of a particular course to display :")
        print()
        print("\t      Course          File Name")
        for i in range(len(fileNameLst)): #display course & file name
            print("\t<%d> %10s ------ %s"%((i+1),fileNameLst[i][0],fileNameLst[i][1]))
            optLst.append(str(i+1))
        
        print()
        print("\tEnter <B> to Back to The System Configuration")
        print("\tEnter <Q> to Exit")
        print(dashLn)
        opt=input("\tSelect option >> ").upper()
        if opt=="Q":
            stopProg()
        elif opt=="B":
            loop=False
        elif not opt in optLst:
            input(inOpt)
        else:
            fileName=fileNameLst[int(opt)-1][1]
            crsCode=fileNameLst[int(opt)-1][0]
            crsDesc=fileNameLst[int(opt)-1][-1]
            assRec=openFile("assess") #to calculate total weightage
            totWgt=0
            recLst=[]
            for i in range(len(assRec)): #to extract all assessment type of a course
                if assRec[i][0]==crsCode:
                    recLst.append(assRec[i])
            for j in range (len(recLst)): #to extract each assessment type of a course
                weightage=recLst[j][3]
                totWgt+=float(weightage)
            if totWgt!=1:
                input("\tTotal weightage of this course is not equal to 1\n\tPlease make amendment at assessment maintenance\n\tPress ENTER to continue")
            elif len(recLst)!=4:
                input("\tOnly course that consist of 4 types of assessment can be viewed\n\tPlease make amendment at assessment maintenance\n\tPress ENTER to continue")
            else:
                loop=True
                while loop:
                    newRec=displayRec(crsCode,crsDesc,fileName)
                    print(dashLn)
                    print("\tEnter <S> to sort the data")
                    print("\tEnter <B> to back to the System Configuration Menu")
                    print("\tEnter <Q> to Exit")
                    print(dashLn)
                    opt=input("\tSelect option  >> ").upper()
                    if not opt in ["S","B","Q"]:
                        input(inOpt)
                    elif opt=="B":
                        loop=False
                    elif opt=="Q":
                        stopProg()
                    else:
                        resultSort(crsCode,crsDesc,newRec)

        
if __name__=="__main__":   
    loginMenu()
