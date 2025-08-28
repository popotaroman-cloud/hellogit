from gspread import authorize, exceptions
from google.oauth2.service_account import Credentials
import os
import io
from dotenv import load_dotenv
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive'
]

creds = None
client = None
spreadsheet_id = None
sheet_id = None

def loadfile(folder_id):
    global client,creds
    try:
        service = build('drive', 'v3', credentials=creds)
        query = f"mimeType = 'text/x-python' and '{folder_id}' in parents and trashed=false"

        results = service.files().list(
            q=query,
            pageSize=100,  # ดึงได้สูงสุด 100 รายการต่อครั้ง
            fields="files(id, name,mimeType)"  # ขอข้อมูลแค่ ID และ ชื่อไฟล์
        ).execute()
        items = results.get('files', [])

        if not items:
            print('ไม่พบไฟล์ในโฟลเดอร์นี้')
        else:
            print(f'ไฟล์ทั้งหมดในโฟลเดอร์ (ID: {folder_id}):')
            for item in items:
                # พิมพ์ชื่อไฟล์ และ ID ของไฟล์นั้นๆ
                print(f"- {item['name']} (ID: {item['id']}) {item['mimeType']}")
    except Exception as e:
        print(f"เกิดข้อผิดพลาดที่ไม่คาดคิด: {e}")

def load_cred(credentialFile):
    global creds
    global client
    try:
        if os.path.exists(credentialFile):
            creds = Credentials.from_service_account_file(credentialFile, scopes=SCOPES)
        client = authorize(creds)
    except Exception as e:
        print(f"เกิดข้อผิดพลาดที่ไม่คาดคิด: {e}")

def load_mainSheet(sheetFileName,sheetName):
    all_values = None
    try:
        spreadsheet = client.open(sheetFileName)
        worksheet = spreadsheet.worksheet(sheetName)
        all_values = worksheet.get_all_values()

    except Exception as e:
        print(f"เกิดข้อผิดพลาดที่ไม่คาดคิด: {e}")
    return all_values

def main():
    load_dotenv()
    sheetName = os.getenv('YOUR_GOOGLE_SHEET_NAME')
    credentialFile = os.getenv('PATH_TO_YOUR_CREDENTIALS_FILE')
    load_cred(credentialFile)
    allValue = load_mainSheet(sheetName,'studentName')
    #print(allValue[1][3])
    loadfile(allValue[1][3])
    #loadfile('1emI5pC1_1BuB681vYetTfR4gBT3GfAH4')
    #parentF('1emI5pC1_1BuB681vYetTfR4gBT3GfAH4')
if __name__ == '__main__':
    main()