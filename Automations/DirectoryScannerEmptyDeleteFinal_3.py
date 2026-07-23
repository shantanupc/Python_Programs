#####################################################################
#   
#   Importing required libraries
#
#####################################################################

import os
import sys
import time
import schedule
import hashlib

#####################################################################
#   
#   Function name :      Logger
#   Input :              Statistics collected from other functions
#   Description :        Deletes all empty files periodically
#   Date :               20/07/2026
#   Author :             Shantanu Pradip Chimote
#
#####################################################################

def Logger(TotalFiles, EmptyFiles, DuplicateFiles):
    print("Generating log file...")
    Border = "-"*40

    timestamp = time.ctime()
    
    LogFileName = "Marvellous_%s.log"%(timestamp)
    LogFileName = LogFileName.replace(" ","_")
    LogFileName = LogFileName.replace(":","_")

    print("Log file gets created with name: ",LogFileName)
    
    fobj = open(LogFileName,"w")

    fobj.write(Border+"\n")
    fobj.write("Marvellous Automation Script \n")
    fobj.write(Border+"\n\n")

    fobj.write(f"Total Files Scanned: {TotalFiles}\n")
    fobj.write(f"Total Empty Files found and deleted: {EmptyFiles}\n")
    fobj.write(f"Total Duplicate Files found and deleted: {DuplicateFiles}\n\n")

    fobj.write(Border+"\n")
    fobj.write("Log File created at: "+timestamp)
    fobj.write("\n"+Border+"\n")

    fobj.close()

#####################################################################
#   
#   Function name :      DeleteEmpty
#   Input :              Name of Directory
#   Description :        Deletes all empty files periodically
#   Date :               19/07/2026
#   Author :             Shantanu Pradip Chimote
#
#####################################################################

def DeleteEmpty(DirectoryPath):
    TotalFiles = 0
    EmptyFiles = 0

    print("Scanning Directory...")
    for FolderName, SubFolder, FileName in os.walk(DirectoryPath):
        for fname in FileName:
            TotalFiles = TotalFiles + 1

            fname = os.path.join(FolderName,fname)

            if(os.path.getsize(fname) == 0):
                EmptyFiles = EmptyFiles + 1
                os.remove(fname)    
    print("Scanning Completed")
    print("Deleting empty files...")
    
    return TotalFiles,EmptyFiles

#####################################################################
#   
#   Function name :      CalculateChecksum
#   Input :              Name of File
#   Description :        Calculates MD5 checksum of files
#   Date :               20/07/2026
#   Author :             Shantanu Pradip Chimote
#
#####################################################################

def CalculateChecksum(FileName):
    fobj = open(FileName,"rb")

    hobj = hashlib.md5()

    Buffer = fobj.read(1000)

    while(len(Buffer) > 0):
        hobj.update(Buffer)
        Buffer = fobj.read(1000)

    fobj.close()

    return hobj.hexdigest()

#####################################################################
#   
#   Function name :      DeleteDuplicate
#   Input :              Name of Directory
#   Description :        Deletes all duplicate files periodically
#   Date :               20/07/2026
#   Author :             Shantanu Pradip Chimote
#
#####################################################################

def DeleteDuplicate(DirectoryPath):
    print("Deleting duplicate files...")
    DuplicateFiles = 0

    RetHash = dict()
    for FolderName, SubFolder, FileName in os.walk(DirectoryPath):
        for fname in FileName:
            fname = os.path.join(FolderName,fname)
            
            checksum = CalculateChecksum(fname)

            if checksum in RetHash:
                RetHash[checksum].append(fname)
            else:
                RetHash[checksum] = [fname]

    for flist in RetHash.values():
        for file in flist[1:]:
            DuplicateFiles = DuplicateFiles + 1
            os.remove(file)

    return DuplicateFiles

#####################################################################
#   
#   Function name :      RunAutomation
#   Input :              Name of Directory
#   Description :        It calls automation functions
#   Date :               20/07/2026
#   Author :             Shantanu Pradip Chimote
#
#####################################################################

def RunAutomation(DirectoryPath):
    Ret = False

    Ret = os.path.exists(DirectoryPath)
    if(Ret == False):
        print("Marvellous Automation Error: There is no such directory with name",DirectoryPath)
        return
    
    Ret = os.path.isdir(DirectoryPath)   
    if(Ret == False):
        print("Marvellous Automation Error: It is not a directory with name ",DirectoryPath)
        return

    Ret = DeleteEmpty(DirectoryPath)
    DuplicateFiles = DeleteDuplicate(DirectoryPath)

    TotalFiles = Ret[0]
    EmptyFiles = Ret[1]

    Logger(TotalFiles, EmptyFiles, DuplicateFiles)

#####################################################################
#   
#   Function name :      main
#   Input :              Command line arguments
#   Description :        It controls the script
#   Date :               19/07/2026
#   Author :             Shantanu Pradip Chimote
#
#####################################################################

def main():
    Border = "-"*40

    print(Border)
    print("Marvellous Automation Script")
    print(Border)

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This automation script is used to travel the directory")
            print("For better usage please check --u flag")
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Please execute the script as")
            print("python FileName.py DirectoryName")
            #print(f"python {sys.argv[0]} DirectoryName")
            print("DirectoryName should be absolute path")
        else:
            schedule.every(1).minute.do(RunAutomation,sys.argv[1])

            while(True):
                schedule.run_pending()
                time.sleep(1)

    else:
        print("Invalid number of arguments")
        print("Please use --h or --u for more information")

    print(Border)
    print("Thank You for using Marvellous Automation Script")
    print(Border)

#####################################################################
#   
#   Starter of the automation script
#
#####################################################################

if __name__ == "__main__":
    main()