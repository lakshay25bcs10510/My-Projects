import mysql.connector
from tabulate import tabulate
mydb=mysql.connector.connect(host="localhost",user="root",passwd="dps123",charset="utf8")
cur=mydb.cursor()
cur.execute("create database if not exists PA")
cur.execute("use PA")
cur.execute("create table if not exists Pet(PetID varchar(4) primary key,PetName varchar(10),Species varchar(10),Breed varchar(20),\
Status varchar(15),Avl varchar(1))");
cur.execute("create table if not exists Adopter(AdopterID varchar(4) primary key,AdopterName varchar(20),PhoneNumber varchar(10),\
EMail varchar(25),NameOfPetAdopted varchar(10),AdoptionDate date,Avl varchar(1))");
cur.execute("create table if not exists Application(AppID varchar(4) primary key,AdopterID varchar(4),AdopterName varchar(20),\
PetName varchar(10),AppDate date,AppStatus varchar(15),Avl varchar(1))");
cur.execute("create table if not exists Employee(EmpID varchar(4) primary key,EmpName varchar(20),PhoneNumber varchar(10),\
Salary varchar(6),HireDate date,Avl varchar(1))");
while True:
    print("------------------------------------------------------------------------------")
    print("MENU".center(78,"-"))
    print(" \t \t \t 1.Pet Management \n"
          " \t \t \t 2.Adopter Management \n"
          " \t \t \t 3.Application Management \n"
          " \t \t \t 4.Employee Management \n"
          " \t \t \t 5.View Tables \n"
          " \t \t \t 6.Exit")
    a=int(input(" \t \t \t Choose an option(1/2/3/4/5/6):"))
    if a==1:
        while True:
            print("------------------------------------------------------------------------------")
            print("Pet Management".center(78,"-"))
            print(" \t \t 1.Add Pet Details \n"
                  " \t \t 2.Update Pet Details \n"
                  " \t \t 3.Delete Pet Details \n"
                  " \t \t 4.View Specific Pet \n"
                  " \t \t 5.View All Pets \n"
                  " \t \t 6.Return To Main Menu")
            ch=int(input(" \t \t Choose an option(1/2/3/4/5/6):"))
            print("------------------------------------------------------------------------------")
            if ch==1:
                ID1="P"
                cur.execute("select petid from pet");
                b=cur.fetchall()
                if len(b)==0:
                    ID2="001"
                else:
                    for i in b:
                        s=i[-1]
                        if s[2:]=="09":
                            m=int(s[-1])+1
                            ID2="0"+str(m)
                        elif s[2]=="0":
                            m=int(s[-1])+1
                            ID2="00"+str(m)
                        elif s[2]!="0":
                            m=int(s[2:])+1
                            ID2="0"+str(m)
                ID=ID1+ID2
                print("ID:",ID)
                name=input("enter Pet name:")
                while True:
                    if not name:
                        print("This option cannot be blank.")
                        name=input("enter Pet name:")
                    else:
                        break
                sp=input("enter Pet species:")
                while True:
                    if not sp:
                        print("This option cannot be blank.")
                        sp=input("enter Pet species:")
                    else:
                        break
                br=input("enter Pet breed:")
                while True:
                    if not br:
                        print("This option cannot be blank.")
                        br=input("enter Pet breed:")
                    else:
                        break
                st=input("enter Pet status(adopted/available):")
                while True:
                    if not st:
                        print("This option cannot be blank.")
                        st=input("enter Pet status(adopted/available):")
                    else:
                        break
                avl="Y"
                cur.execute("insert into Pet values('"+ID+"','"+name+"','"+sp+"','"+br+"','"+st+"','"+avl+"')");
                mydb.commit()
                print("Record Added")
            elif ch==2:
                try:
                    cur.execute("select * from Pet");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["PET ID","PET NAME","SPECIES","BREED","STATUS","AVL"], tablefmt='psql'))
                    ID=input("enter PetID of pet to update:")
                    while True:
                        if not ID:
                            print("This option cannot be blank.")
                            ID=input("enter PetID of pet to update:")
                        else:
                            break
                    cur.execute("select * from Pet where petid='"+ID+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["PET ID","PET NAME","SPECIES","BREED","STATUS","AVL"], tablefmt='psql'))
                    print("Feild names to update: \n"
                          "1.PetName \n"
                          "2.Species \n"
                          "3.Breed \n"
                          "4.Status")
                    b=int(input("enter the column to change(1/2/3/4):"))
                    if b==1:
                        name=input("enter Pet name:")
                        while True:
                            if not name:
                                print("This option cannot be blank.")
                                name=input("enter Pet name:")
                            else:
                                break
                        cur.execute("update pet set PetName='"+name+"' where petid='"+ID+"'");
                    elif b==2:
                        sp=input("enter Pet species:")
                        while True:
                            if not sp:
                                print("This option cannot be blank.")
                                sp=input("enter Pet species:")
                            else:
                                break
                        cur.execute("update pet set species='"+sp+"' where petid='"+ID+"'");
                    elif b==3:
                        br=input("enter Pet breed:")
                        while True:
                            if not br:
                                print("This option cannot be blank.")
                                br=input("enter Pet breed:")
                            else:
                                break
                        cur.execute("update pet set breed='"+br+"' where petid='"+ID+"'");
                    elif b==4:
                        st=input("enter Pet status(adopted/available):")
                        while True:
                            if not st:
                                print("This option cannot be blank.")
                                st=input("enter Pet status(adopted/available):")
                            else:
                                break
                        cur.execute("update pet set status='"+st+"' where petid='"+ID+"'");
                    mydb.commit()
                    print("Record Updated")
                    cur.execute("select * from Pet where petid='"+ID+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["PET ID","PET NAME","SPECIES","BREED","STATUS","AVL"], tablefmt='psql'))
                except Exception:
                    print("Error! Correct the mistake.")
            elif ch==3:
                try:
                    avl="y"
                    cur.execute("select * from Pet where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["PET ID","PET NAME","SPECIES","BREED","STATUS","Avl"], tablefmt='psql'))
                    ID=input("enter PetID to remove:")
                    while True:
                        if not ID:
                            print("This option cannot be blank.")
                            ID=input("enter PetID to remove:")
                        else:
                            break
                    avl="n"
                    cur.execute("update Pet set avl='"+avl+"' where PetID='"+ID+"'");
                    mydb.commit()
                    print("Record Removed")
                except Exception:
                    print("Error! Correct the mistake.")
            elif ch==4:
                ID=input("enter PetID to view:")
                while True:
                    if not ID:
                        print("This option cannot be blank.")
                        ID=input("enter PetID to view:")
                    else:
                        break
                cur.execute("select * from Pet where PetID='"+ID+"'");
                rows=cur.fetchall()
                print(tabulate(rows,headers=["PET ID","PET NAME","SPECIES","BREED","STATUS","Avl"], tablefmt='psql'))
            elif ch==5:
                print("1.Print all records \n"
                      "2.Print only available records \n"
                      "3.Print only deleted records")
                b=int(input("choose an option(1/2/3):"))
                if b==1:
                    cur.execute("select * from Pet");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["PET ID","PET NAME","SPECIES","BREED","STATUS","Avl"], tablefmt='psql'))
                elif b==2:
                    avl="y"
                    cur.execute("select * from Pet where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["PET ID","PET NAME","SPECIES","BREED","STATUS","Avl"], tablefmt='psql'))
                else:
                    avl="n"
                    cur.execute("select * from Pet where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["PET ID","PET NAME","SPECIES","BREED","STATUS","Avl"], tablefmt='psql'))
            else:
                break
    elif a==2:
        while True:
            print("------------------------------------------------------------------------------")
            print("Adopter Management".center(78,"-"))
            print(" \t \t 1.Add Adopter Details \n"
                  " \t \t 2.Update Adopter Details \n"
                  " \t \t 3.Delete Adopter Details \n"
                  " \t \t 4.View Specific Adopter \n"
                  " \t \t 5.View All Adopters \n"
                  " \t \t 6.Return To Main Menu")
            ch=int(input(" \t \t Choose an option(1/2/3/4/5/6):"))
            print("------------------------------------------------------------------------------")
            if ch==1:
                try:
                    ID1="A"
                    cur.execute("select adopterid from adopter");
                    b=cur.fetchall()
                    if len(b)==0:
                        ID2="001"
                    else:
                        for i in b:
                            s=i[-1]
                            if s[2:]=="09":
                                m=int(s[-1])+1
                                ID2="0"+str(m)
                            elif s[2]=="0":
                                m=int(s[-1])+1
                                ID2="00"+str(m)
                            elif s[2]!="0":
                                m=int(s[2:])+1
                                ID2="0"+str(m)
                    ID=ID1+ID2
                    print("ID:",ID)
                    name=input("enter Adopter name:")
                    while True:
                        if not name:
                            print("This option cannot be blank.")
                            name=input("enter Adopter name:")
                        else:
                            break
                    while True:
                        num=input("enter Phone no:")
                        if not num:
                            print("This option cannot be blank.")
                        else:
                            if num.isalpha():
                                print("Phone number cannot be in alphabets")
                            elif len(num)!=10:
                                print("Phone number has to be 10 digits")
                            else:
                                break
                    em=input("enter E Mail Address:")
                    while True:
                        if not em:
                            print("This option cannot be blank.")
                            em=input("enter E Mail Address:")
                        else:
                            break
                    pname=input("enter name of pet adopted:")
                    while True:
                        if not pname:
                            print("This option cannot be blank.")
                            pname=input("enter name of pet adopted:")
                        else:
                            break
                    ad=input("enter Adoption Date:")
                    while True:
                        if not ad:
                            print("This option cannot be blank.")
                            ad=input("enter Adoption Date:")
                        else:
                            break
                    avl="y"
                    cur.execute("insert into Adopter values('"+ID+"','"+name+"','"+num+"','"+em+"','"+pname+"','"+ad+"','"+avl+"')");
                    mydb.commit()
                    print("Record Added")
                except Exception:
                    print("Date format is incorrect. \n"
                          "Enter in YYYY-MM-DD format.")
                    while True:
                        try:
                            ad=input("enter Adoption Date:")
                            while True:
                                if not ad:
                                    print("This option cannot be blank.")
                                    ad=input("enter Adoption Date:")
                                else:
                                    break
                            cur.execute("insert into Adopter values('"+ID+"','"+name+"','"+num+"','"+em+"','"+pname+"','"+ad+"','"+avl+"')");
                            break
                        except Exception:
                            print("Date format is incorrect. \n"
                                  "Enter in YYYY-MM-DD format.")
                    mydb.commit()
                    print("Record Added")
            elif ch==2:
                try:
                    cur.execute("select * from Adopter");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["ADOPTER ID","ADOPTER NAME","PHONE NUMBER","E-MAIL","NAME OF PET ADOPTED",\
                                                 "ADOPION DATE","Avl"], tablefmt='psql'))
                    ID=input("enter Adopter ID to update:")
                    while True:
                        if not ID:
                            print("This option cannot be blank.")
                            ID=input("enter Adopter ID to update:")
                        else:
                            break
                    cur.execute("select * from Adopter where adopterid='"+ID+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["ADOPTER ID","ADOPTER NAME","PHONE NUMBER","E-MAIL","NAME OF PET ADOPTED",\
                                                 "ADOPION DATE","Avl"], tablefmt='psql'))
                    print("Feild names to update: \n"
                          "1.AdopterName \n"
                          "2.PhoneNumber \n"
                          "3.E-mail \n"
                          "4.NameOfPetAdopted \n"
                          "5.AdoptionDate")
                    b=int(input("enter the column to change(1/2/3/4/5):"))
                    if b==1:
                        name=input("enter Adopter name:")
                        while True:
                            if not name:
                                print("This option cannot be blank.")
                                name=input("enter Adopter name:")
                            else:
                                break
                        cur.execute("update Adopter set AdopterName='"+name+"' where Adopterid='"+ID+"'");
                    elif b==2:
                        while True:
                            num=input("enter Phone no:")
                            if not num:
                                print("This option cannot be blank.")
                            else:
                                if num.isalpha():
                                    print("Phone number cannot be in alphabets")
                                elif len(num)!=10:
                                    print("Phone number has to be 10 digits")
                                else:
                                    break
                        cur.execute("update Adopter set phonenumber='"+num+"' where Adopterid='"+ID+"'");
                    elif b==3:
                        em=input("enter E Mail Address:")
                        while True:
                            if not em:
                                print("This option cannot be blank.")
                                em=input("enter E Mail Address:")
                            else:
                                break
                            cur.execute("update Adopter set email='"+em+"' where Adopterid='"+ID+"'");
                    elif b==4:
                        pname=input("enter name of pet adopted:")
                        while True:
                            if not pname:
                                print("This option cannot be blank.")
                                pname=input("enter name of pet adopted:")
                            else:
                                break
                        cur.execute("update Adopter set Nameofpetadopted='"+pname+"' where Adopterid='"+ID+"'");
                    else:
                        ad=input("enter Adoption Date:")
                        while True:
                            if not ad:
                                print("This option cannot be blank.")
                                ad=input("enter Adoption Date:")
                            else:
                                break
                        cur.execute("update Adopter set Adoptiondate='"+ad+"' where Adopterid='"+ID+"'");
                    mydb.commit()
                    print("Record Updated")
                except Exception:
                    print("Date format is incorrect. \n"
                          "Enter in YYYY-MM-DD format.")
                    while True:
                        try:
                            ad=input("enter Adoption Date:")
                            while True:
                                if not ad:
                                    print("This option cannot be blank.")
                                    ad=input("enter Adoption Date:")
                                else:
                                    break
                            cur.execute("update Adopter set Adoptiondate='"+ad+"' where Adopterid='"+ID+"'");
                            break
                        except Exception:
                            print("Date format is incorrect. \n"
                                  "Enter in YYYY-MM-DD format.")
                    mydb.commit()
                    print("Record Added")
            elif ch==3:
                try:
                    avl="y"
                    cur.execute("select * from adopter where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["ADOPTER ID","ADOPTER NAME","PHONE NUMBER","E-MAIL","NAME OF PET ADOPTED",\
                                             "ADOPION DATE","AVL"], tablefmt='psql'))
                    ID=input("enter Adopter ID to remove:")
                    while True:
                        if not ID:
                            print("This option cannot be blank.")
                            ID=input("enter Adopter ID to remove:")
                        else:
                            break
                    avl="n"
                    cur.execute("update adopter set avl='"+avl+"' where adopterID='"+ID+"'");
                    mydb.commit()
                    print("Record Removed")
                except Exception:
                    print("Error! Correct the mistake.")
            elif ch==4:
                ID=input("enter AdopterID to view:")
                while True:
                    if not ID:
                        print("This option cannot be blank.")
                        ID=input("enter Adopter ID to view:")
                    else:
                        break
                cur.execute("select * from Adopter where AdopterID='"+ID+"'");
                rows=cur.fetchall()
                print(tabulate(rows,headers=["ADOPTER ID","ADOPTER NAME","PHONE NUMBER","E-MAIL","NAME OF PET ADOPTED",\
                                             "ADOPION DATE","AVL"], tablefmt='psql'))
            elif ch==5:
                print("1.Print all records \n"
                      "2.Print only available records \n"
                      "3.Print only deleted records")
                b=int(input("choose an option(1/2/3):"))
                if b==1:
                    cur.execute("select * from adopter");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["ADOPTER ID","ADOPTER NAME","PHONE NUMBER","E-MAIL","NAME OF PET ADOPTED",\
                                             "ADOPION DATE","AVL"], tablefmt='psql'))
                elif b==2:
                    avl="y"
                    cur.execute("select * from adopter where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["ADOPTER ID","ADOPTER NAME","PHONE NUMBER","E-MAIL","NAME OF PET ADOPTED",\
                                             "ADOPION DATE","AVL"], tablefmt='psql'))
                else:
                    avl="n"
                    cur.execute("select * from adopter where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["ADOPTER ID","ADOPTER NAME","PHONE NUMBER","E-MAIL","NAME OF PET ADOPTED",\
                                             "ADOPION DATE","AVL"], tablefmt='psql'))
            else:
                break
    elif a==3:
        while True:
            print("------------------------------------------------------------------------------")
            print("Application Management".center(78,"-"))
            print(" \t \t 1.Add Aplication Details \n"
                  " \t \t 2.Update Aplication Details \n"
                  " \t \t 3.Remove Application Details \n"
                  " \t \t 4.View Specific Aplication \n"
                  " \t \t 5.View All Aplications \n"
                  " \t \t 6.Return To Main Menu")
            ch=int(input(" \t \t Choose an option(1/2/3/4/5):"))
            print("------------------------------------------------------------------------------")
            if ch==1:
                try:
                    ID1="AP"
                    cur.execute("select appid from application");
                    b=cur.fetchall()
                    if len(b)==0:
                        ID2="01"
                    else:
                        for i in b:
                            s=i[-1]
                            if s[2:]=="09":
                                m=int(s[-1])+1
                                ID2=str(m)
                            elif s[2]=="0":
                                m=int(s[-1])+1
                                ID2="0"+str(m)
                            elif s[2]!="0":
                                m=int(s[2:])+1
                                ID2=str(m)
                    ID=ID1+ID2
                    print("ID:",ID)
                    aID1="A"
                    cur.execute("select adopterid from adopter");
                    c=cur.fetchall()
                    if len(c)==0:
                        aID2="001"
                    else:
                        for i in b:
                            s=i[-1]
                            if s[2:]=="09":
                                m=int(s[-1])+1
                                aID2="0"+str(m)
                            elif s[2]=="0":
                                m=int(s[-1])+1
                                aID2="00"+str(m)
                            elif s[2]!="0":
                                m=int(s[2:])+1
                                aID2="0"+str(m)
                    aID=aID1+aID2
                    name=input("enter Adopter name:")
                    while True:
                        if not name:
                            print("This option cannot be blank.")
                            name=input("enter Adopter name:")
                        else:
                            break
                    pname=input("enter name of pet applicated for:")
                    while True:
                        if not pname:
                            print("This option cannot be blank.")
                            pname=input("enter name of pet applicated for:")
                        else:
                            break
                    ad=input("enter Application Date:")
                    while True:
                        if not ad:
                            print("This option cannot be blank.")
                            ad=input("enter Application Date:")
                        else:
                            break
                    st=input("enter application status(approved/pending/rejected):")
                    while True:
                        if not st:
                            print("This option cannot be blank.")
                            st=input("enter application status(approved/pending/rejected):")
                        else:
                            break
                    avl="y"
                    cur.execute("insert into Application values('"+ID+"','"+aID+"','"+name+"','"+pname+"','"+ad+"','"+st+"','"+avl+"')");
                    mydb.commit()
                    print("Record Added")
                except Exception:
                    print("Date format is incorrect. \n"
                          "Enter in YYYY-MM-DD format.")
                    while True:
                        try:
                            ad=input("enter Application Date:")
                            while True:
                                if not ad:
                                    print("This option cannot be blank.")
                                    ad=input("enter Application Date:")
                                else:
                                    break
                            cur.execute("insert into Application values('"+ID+"','"+aID+"','"+name+"','"+pname+"','"+ad+"','"+st+"','"+avl+"')");
                            break
                        except Exception:
                            print("Date format is incorrect. \n"
                                  "Enter in YYYY-MM-DD format.")
                    mydb.commit()
                    print("Record Added")
            elif ch==2:
                try:
                    cur.execute("select * from Application");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["APPLICATION ID","ADOPTER ID","ADOPTER NAME","PET NAME","APPLICATION DATE",\
                                                 "APPLICATION STATUS","AVL"], tablefmt='psql'))
                    ID=input("enter Application ID to update:")
                    while True:
                        if not ID:
                            print("This option cannot be blank.")
                            ID=input("enter Application ID to update:")
                        else:
                            break
                    cur.execute("select * from Application where appid='"+ID+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["APPLICATION ID","ADOPTER ID","ADOPTER NAME","PET NAME","APPLICATION DATE",\
                                                 "APPLICATION STATUS","AVL"], tablefmt='psql'))
                    print("Feild names to update: \n"
                          "1.AdopterName \n"
                          "2.PetName \n"
                          "3.ApplicationDate \n"
                          "4.ApplictionStatus")
                    b=int(input("enter the column to change(1/2/3/4):"))
                    if b==1:
                        name=input("enter Adopter name:")
                        while True:
                            if not name:
                                print("This option cannot be blank.")
                                name=input("enter Adopter name:")
                            else:
                                break
                        cur.execute("update Application set AdopterName='"+name+"' where Appid='"+ID+"'");
                    elif b==2:
                        pname=input("enter name of pet applicated for:")
                        while True:
                            if not pname:
                                print("This option cannot be blank.")
                                pname=input("enter name of pet applicated for:")
                            else:
                                break
                        cur.execute("update Application set PetName='"+pname+"' where Appid='"+ID+"'");
                    elif b==3:
                        ad=input("enter Application Date:")
                        while True:
                            if not ad:
                                print("This option cannot be blank.")
                                ad=input("enter Application Date:")
                            else:
                                break
                        cur.execute("update Application set AppDate='"+ad+"' where Appid='"+ID+"'");
                    else:
                        st=input("enter application status(approved/pending/rejected):")
                        while True:
                            if not st:
                                print("This option cannot be blank.")
                                st=input("enter application status(approved/pending/rejected):")
                            else:
                                break
                        cur.execute("update Application set AppStatus='"+st+"' where Appid='"+ID+"'");
                    mydb.commit()
                    print("Record Updated")
                    cur.execute("select * from Application where appid='"+ID+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["APPLICATION ID","ADOPTER ID","ADOPTER NAME","PET NAME","APPLICATION DATE",\
                                                 "APPLICATION STATUS","AVL"], tablefmt='psql'))
                except Exception:
                    print("Date format is incorrect. \n"
                          "Enter in YYYY-MM-DD format.")
                    while True:
                        try:
                            ad=input("enter Application Date:")
                            while True:
                                if not ad:
                                    print("This option cannot be blank.")
                                    ad=input("enter Application Date:")
                                else:
                                    break
                            cur.execute("update Application set AppDate='"+ad+"' where Appid='"+ID+"'");
                            break
                        except Exception:
                            print("Date format is incorrect. \n"
                                  "Enter in YYYY-MM-DD format.")
                    mydb.commit()
                    print("Record Added")
            elif ch==3:
                try:
                    avl="y"
                    cur.execute("select * from application where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["APPLICATION ID","ADOPTER ID","ADOPTER NAME","PET NAME","APPLICATION DATE",\
                                                 "APPLICATION STATUS","AVL"], tablefmt='psql'))
                    ID=input("enter Application ID to remove:")
                    while True:
                        if not ID:
                            print("This option cannot be blank.")
                            ID=input("enter Application ID to remove:")
                        else:
                            break
                    avl="n"
                    cur.execute("update Application set avl='"+avl+"' where appID='"+ID+"'");
                    mydb.commit()
                    print("Record Removed")
                except Exception:
                    print("Error! Correct the mistake.")
            elif ch==4:
                ID=input("enter ApplicationID to view:")
                while True:
                    if not ID:
                        print("This option cannot be blank.")
                        ID=input("enter Application ID to view:")
                    else:
                        break
                cur.execute("select * from Application where AppID='"+ID+"'");
                rows=cur.fetchall()
                print(tabulate(rows,headers=["APPLICATION ID","ADOPTER ID","ADOPTER NAME","PET NAME","APPLICATION DATE",\
                                                 "APPLICATION STATUS","AVL"], tablefmt='psql'))
            elif ch==5:
                print("1.Print all records \n"
                      "2.Print only available records \n"
                      "3.Print only deleted records")
                b=int(input("choose an option(1/2/3):"))
                if b==1:
                    cur.execute("select * from application");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["APPLICATION ID","ADOPTER ID","ADOPTER NAME","PET NAME","APPLICATION DATE",\
                                                 "APPLICATION STATUS","AVL"], tablefmt='psql'))
                elif b==2:
                    avl="y"
                    cur.execute("select * from application where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["APPLICATION ID","ADOPTER ID","ADOPTER NAME","PET NAME","APPLICATION DATE",\
                                                 "APPLICATION STATUS","AVL"], tablefmt='psql'))
                else:
                    avl="n"
                    cur.execute("select * from application where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["APPLICATION ID","ADOPTER ID","ADOPTER NAME","PET NAME","APPLICATION DATE",\
                                                 "APPLICATION STATUS","AVL"], tablefmt='psql'))
                cur.execute("select * from Application");
                rows=cur.fetchall()
            else:
                break
    elif a==4:
        while True:
            print("------------------------------------------------------------------------------")
            print("Employee Management".center(78,"-"))
            print(" \t \t 1.Add Employee Details \n"
                  " \t \t 2.Update Employee Details \n"
                  " \t \t 3.Delete Employee Details \n"
                  " \t \t 4.View Specific Employee \n"
                  " \t \t 5.View All Employee \n"
                  " \t \t 6.Return To Main Menu")
            ch=int(input(" \t \t Choose an option(1/2/3/4/5/6):"))
            print("------------------------------------------------------------------------------")
            if ch==1:
                try:
                    ID1="E"
                    cur.execute("select empid from employee");
                    b=cur.fetchall()
                    if len(b)==0:
                        ID2="001"
                    else:
                        for i in b:
                            s=i[-1]
                            if s[2:]=="09":
                                m=int(s[-1])+1
                                ID2="0"+str(m)
                            elif s[2]=="0":
                                m=int(s[-1])+1
                                ID2="00"+str(m)
                            elif s[2]!="0":
                                m=int(s[2:])+1
                                ID2="0"+str(m)
                    ID=ID1+ID2
                    print("ID:",ID)
                    name=input("enter Employee name:")
                    while True:
                        if not name:
                            print("This option cannot be blank.")
                            name=input("enter Employee name:")
                        else:
                            break
                    while True:
                        num=input("enter Phone no:")
                        if not num:
                            print("This option cannot be blank.")
                        else:
                            if num.isalpha():
                                print("Phone number cannot be in alphabets")
                            elif len(num)!=10:
                                print("Phone number has to be 10 digits")
                            else:
                                break
                    sl=input("enter salary")
                    while True:
                        if not sl:
                            print("This option cannot be blank.")
                            sl=input("enter salary:")
                        else:
                            break
                    hd=input("enter Hire Date:")
                    while True:
                        if not hd:
                            print("This option cannot be blank.")
                            hd=input("enter Hire date:")
                        else:
                            break
                    avl="y"
                    cur.execute("insert into Employee values('"+ID+"','"+name+"','"+num+"','"+sl+"','"+hd+"','"+avl+"')");
                    mydb.commit()
                    print("Record Added")
                except Exception:
                    print("Date format is incorrect. \n"
                          "Enter in YYYY-MM-DD format.")
                    while True:
                        try:
                            ad=input("enter Hire Date:")
                            while True:
                                if not ad:
                                    print("This option cannot be blank.")
                                    ad=input("enter Hire Date:")
                                else:
                                    break
                            cur.execute("insert into Employee values('"+ID+"','"+name+"','"+num+"','"+sl+"','"+hd+"','"+avl+"')");
                            break
                        except Exception:
                            print("Date format is incorrect. \n"
                                  "Enter in YYYY-MM-DD format.")
                    mydb.commit()
                    print("Record Added")
            elif ch==2:
                try:
                    cur.execute("select * from Employee");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["EMPLOYEE ID","EMPLOYEE NAME","PHONENUMBER","SALARY","HIRE DATE","AVL"], tablefmt='psql'))
                    ID=input("enter Employee ID to update:")
                    while True:
                        if not ID:
                            print("This option cannot be blank.")
                            ID=input("enter Employee ID to update:")
                        else:
                            break
                    cur.execute("select * from Employee where empid='"+ID+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["EMPLOYEE ID","EMPLOYEE NAME","PHONENUMBER","SALARY","HIRE DATE","AVL"], tablefmt='psql'))
                    print("Feild names to update: \n"
                          "1.EmpName \n"
                          "2.PhoneNumber \n"
                          "3.Salary \n"
                          "4.HireDate")
                    b=int(input("enter the column to change(1/2/3/4):"))
                    if b==1:
                        name=input("enter Employee name:")
                        while True:
                            if not name:
                                print("This option cannot be blank.")
                                name=input("enter Employee name:")
                            else:
                                break
                        cur.execute("update Employee set empName='"+name+"' where empid='"+ID+"'");
                    elif b==2:
                        while True:
                            num=input("enter Phone no:")
                            if not num:
                                print("This option cannot be blank.")
                            else:
                                if num.isalpha():
                                    print("Phone number cannot be in alphabets")
                                elif len(num)!=10:
                                    print("Phone number has to be 10 digits")
                                else:
                                    break
                        cur.execute("update Employee set phonenumber='"+num+"' where empid='"+ID+"'");
                    elif b==3:
                        sl=input("enter salary")
                        while True:
                            if not sl:
                                print("This option cannot be blank.")
                                sl=input("enter salary:")
                            else:
                                break
                        cur.execute("update Employee set salary='"+sl+"' where empid='"+ID+"'");
                    else:
                        hd=input("enter Hire Date:")
                        while True:
                            if not hd:
                                print("This option cannot be blank.")
                                hd=input("enter Hire date:")
                            else:
                                break
                        cur.execute("update Employee set hiredate='"+hd+"' where empid='"+ID+"'");
                    mydb.commit()
                    print("Record Updated")
                    cur.execute("select * from Employee where empid='"+ID+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["EMPLOYEE ID","EMPLOYEE NAME","PHONENUMBER","SALARY","HIRE DATE","AVL"], tablefmt='psql'))
                except Exception:
                    print("Date format is incorrect. \n"
                          "Enter in YYYY-MM-DD format.")
                    while True:
                        try:
                            ad=input("enter Hire Date:")
                            while True:
                                if not ad:
                                    print("This option cannot be blank.")
                                    ad=input("enter Hire Date:")
                                else:
                                    break
                            cur.execute("update Employee set hiredate='"+hd+"' where empid='"+ID+"'");
                            break
                        except Exception:
                            print("Date format is incorrect. \n"
                                  "Enter in YYYY-MM-DD format.")
                    mydb.commit()
                    print("Record Added")
            elif ch==3:
                try:
                    avl="y"
                    cur.execute("select * from employee where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["EMPLOYEE ID","EMPLOYEE NAME","PHONENUMBER","SALARY","HIRE DATE","AVL"], tablefmt='psql'))
                    ID=input("enter ID to remove:")
                    while True:
                        if not ID:
                            print("This option cannot be blank.")
                            ID=input("enter Employee ID to remove:")
                        else:
                            break
                    avl="n"
                    cur.execute("update employee set avl='"+avl+"' where empID='"+ID+"'");
                    mydb.commit()
                    print("Record Removed")
                except Exception:
                    print("Error! Correct the mistake.")
            elif ch==4:
                ID=input("enter employee ID to view:")
                while True:
                    if not ID:
                        print("This option cannot be blank.")
                        ID=input("enter Employee ID to view:")
                    else:
                        break
                cur.execute("select * from Employee where EmpID='"+ID+"'");
                rows=cur.fetchall()
                print(tabulate(rows,headers=["EMPLOYEE ID","EMPLOYEE NAME","PHONENUMBER","SALARY","HIRE DATE","AVL"], tablefmt='psql'))
            elif ch==5:
                print("1.Print all records \n"
                      "2.Print only available records \n"
                      "3.Print only deleted records")
                b=int(input("choose an option(1/2/3):"))
                if b==1:
                    cur.execute("select * from employee");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["EMPLOYEE ID","EMPLOYEE NAME","PHONENUMBER","SALARY","HIRE DATE","AVL"], tablefmt='psql'))
                elif b==2:
                    avl="y"
                    cur.execute("select * from employee where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["EMPLOYEE ID","EMPLOYEE NAME","PHONENUMBER","SALARY","HIRE DATE","AVL"], tablefmt='psql'))
                else:
                    avl="n"
                    cur.execute("select * from employee where Avl='"+avl+"'");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["EMPLOYEE ID","EMPLOYEE NAME","PHONENUMBER","SALARY","HIRE DATE","AVL"], tablefmt='psql'))
                
            else:
                break
    elif a==5:
        try:
            while True:
                print("------------------------------------------------------------------------------ \n"
                      " \t \t 1. Pet Table \n"
                      " \t \t 2. Adopter Table \n"
                      " \t \t 3. Application Table \n"
                      " \t \t 4. Employee Table \n"
                      " \t \t 5. Return to Main Menu")
                ch=int(input(" \t \t Choose an option(1/2/3/4/5):"))
                print("------------------------------------------------------------------------------")
                if ch==1:
                    cur.execute("select * from Pet");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["PET ID","PET NAME","SPECIES","BREED","STATUS","AVL"], tablefmt='psql'))
                elif ch==2:
                    cur.execute("select * from Adopter");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["ADOPTER ID","ADOPTER NAME","PHONE NUMBER","E-MAIL","NAME OF PET ADOPTED",\
                                                     "ADOPION DATE","AVL"], tablefmt='psql'))
                elif ch==3:
                    cur.execute("select * from Application");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["APPLICATION ID","ADOPTER ID","ADOPTER NAME","PET NAME","APPLICATION DATE",\
                                                     "APPLICATION DATE","AVL"], tablefmt='psql'))
                elif ch==4:
                    cur.execute("select * from Employee");
                    rows=cur.fetchall()
                    print(tabulate(rows,headers=["EMPLOYEE ID","EMPLOYEE NAME","PHONENUMBER","SALARY","HIRE DATE","AVL" ], tablefmt='psql'))
                else:
                    break
        except Exception:
            print("Error! Correct the mistake.")
    else:
        break
