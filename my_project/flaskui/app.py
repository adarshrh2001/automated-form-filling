import re
from datetime import date

import pandas as pd
import pdfrw
from flask import Flask, render_template, send_file, request, jsonify, Blueprint
import os, sys, requests, json
from matplotlib.font_manager import json_dump
from random import randint
import os
from googletrans import Translator
import speech_recognition as sr
# from translate import Translator
from gtts import gTTS
import os
import time
import pyglet
import playsound
import requests

app = Flask(__name__, template_folder='templates')
app.config['EXPLAIN_TEMPLATE_LOADING'] = True
isfilling = False
schemelist = ['ಚಿನ್ನದ ಸಾಲದ ನವೀಕರಣ', 'ಪ್ರಧಾನ ಮಂತ್ರಿ ಜನ್ ಧನ್ ಯೋಜನೆ', 'ಕೃಷಿ ಅಮ್ದಾನಿ ಬಿಮಾ ಯೋಜನೆ',
              'ಕಿಸಾನ್ ಕ್ರೆಡಿಟ್ ಕಾರ್ಡ್ ಯೋಜನೆ',
              'ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಯೋಜನೆ', 'ಹಿರಿಯ ನಾಗರಿಕ ಉಳಿತಾಯ ಯೋಜನೆ', 'ಪ್ರಧಾನ ಮಂತ್ರಿ ಮುದ್ರಾ ಯೋಜನೆ', 'ಅಟಲ್ ಪಿಂಚಣಿ ಯೋಜನೆ',
              'ಪ್ರಧಾನ ಮಂತ್ರಿ ಸುರಕ್ಷಾ ಬಿಮಾ ಯೋಜನೆ']
formtype = ['eng', 'kan', 'kan', 'kan', 'kan', 'kan', 'kan', 'kan', 'kan']
schemeno = 5
qcount = 0
qlist = None
answerlist = []
template_pdf = None
outputpdf = 'filledform1.pdf'
strlist = []
ANNOT_KEY = '/Annots'
ANNOT_FIELD_KEY = '/T'
ANNOT_VAL_KEY = '/V'
ANNOT_RECT_KEY = '/Rect'
SUBTYPE_KEY = '/Subtype'
WIDGET_SUBTYPE_KEY = '/Widget'


def getlists(template_input):
    global template_pdf
    # template_pdf = pdfrw.PdfReader(template_input)
    print(template_pdf)
    for page in template_pdf.pages:
        annotations = page[ANNOT_KEY]
        if annotations is None:
            continue
        for annotation in annotations:
            if annotation[SUBTYPE_KEY] == WIDGET_SUBTYPE_KEY:
                if annotation[ANNOT_FIELD_KEY]:
                    key = annotation[ANNOT_FIELD_KEY]
                    strlist.append(str(key))
    for i in range(len(strlist)):
        strlist[i] = strlist[i].strip("()").strip("[]").strip("<>")
    strlistnew = strlist


def fill_pdf(input_pdf_path, output_pdf_path, data_dict):
    global template_pdf
    # template_pdf = pdfrw.PdfReader(input_pdf_path)
    for page in template_pdf.pages:
        annotations = page[ANNOT_KEY]
        if annotations is None:
            continue
        for annotation in annotations:
            if annotation[SUBTYPE_KEY] == WIDGET_SUBTYPE_KEY:
                if annotation[ANNOT_FIELD_KEY]:
                    key = annotation[ANNOT_FIELD_KEY][1:-1]
                    if key in data_dict.keys():
                        if type(data_dict[key]) == bool:
                            if data_dict[key] == True:
                                annotation.update(pdfrw.PdfDict(
                                    AS=pdfrw.PdfName('Yes')))
                        else:
                            annotation.update(
                                pdfrw.PdfDict(V='{}'.format(data_dict[key]))
                            )
                            annotation.update(pdfrw.PdfDict(AP=''))
    template_pdf.Root.AcroForm.update(pdfrw.PdfDict(NeedAppearances=pdfrw.PdfObject('true')))
    pdfrw.PdfWriter().write(output_pdf_path, template_pdf)


def fill_simple_pdf_file(data, template_input, template_output):
    print(template_input)
    global template_pdf
    template_input = template_pdf
    getlists(template_input)
    data_dict = {}
    # dictionary is created based on answer list
    for i in range(len(data)):
        data_dict[strlist[i]] = data[i]
    print(data_dict)
    return fill_pdf(template_input, template_output, data_dict)


@app.route('/')
def home():
    return render_template('index1.html')


@app.route("/download", methods=['POST'])
def download():
    if request.method == 'POST':
        return send_file('filledform1.pdf', mimetype='application/pdf')


@app.route('/extract', methods=['GET', 'POST'])
def extract():
    global isfilling, schemelist, formtype, schemeno, qlist, answerlist, template_pdf, strlist, outputpdf, qcount
    text = request.get_json(force=True)
    print(text)
    # trans = Translator()
    # text = trans.translate(text, src='kn', dest='en')
    # print(text.text)
    if not isfilling:

        payload = json.dumps({"sender": "Rasa", "message": text})
        headers = {'Content-type': 'application/json', 'Accept': 'text/plain'}
        response = requests.request("POST", url="http://localhost:5005/webhooks/rest/webhook", headers=headers,
                                    data=payload)
        response = response.json()
        resp = []
        for i in range(len(response)):
            try:
                resp.append(response[i]['text'])
            except:
                continue
        result = resp
        print(result)
        result = ''.join(result)
        if result.startswith('fillform'):
            isfilling = True
            i = 1
            for scheme in schemelist:
                scheme = re.sub("\s", ".*", scheme)
                scheme = '.*' + scheme + '.*'
                if re.search(scheme, result):
                    schemeno = i
                    break
                else:
                    i = i + 1
                    #####
                    # logic to handle if no scheme matched required
                    #####
            qlist = pd.read_csv('question' + str(schemeno) + '.csv')

            template_pdf = pdfrw.PdfReader('form' + str(schemeno) + '.pdf')
            print(template_pdf)
            if qlist.iloc[qcount, 0] == 'ದಿನಾಂಕ':
                answerlist.append(date.today())
                qcount = qcount + 1
            result = qlist.iloc[qcount, 0]
            print(qcount)
            qcount = qcount + 1
    else:
        answerlist.append(text)
        if qcount < len(qlist) and qlist.iloc[qcount, 0] == 'ದಿನಾಂಕ':
            answerlist.append(date.today())
            qcount = qcount + 1
        if qcount < len(qlist):
            result = qlist.iloc[qcount, 0]
            qcount = qcount + 1
        else:
            # print(template_pdf)
            trans2 = Translator()

            result = 'ಫಾರ್ಮ್ ಭರ್ತಿ ಪ್ರಕ್ರಿಯೆ ಪೂರ್ಣಗೊಂಡಿದೆ'
            for i in range(len(answerlist)):
                try:
                    answerlist[i] = trans2.translate(answerlist[i], dest='en').text
                except:
                    continue

            fill_simple_pdf_file(answerlist, template_pdf, outputpdf)

    trans = Translator()

    try:
        result = trans.translate(result, src='kn', dest='kn').text
    except:
        result = 'ದಯವಿಟ್ಟು ಮತ್ತೊಮ್ಮೆ ಹೇಳಿ'
        result = trans.translate(result, src='kn', dest='kn').text
    print(result)
    tts = gTTS(text=result, lang='kn')
    filename = 'temp.mp3'
    tts.save(filename)

    music = pyglet.media.load(filename, streaming=False)
    music.play()

    time.sleep(music.duration)
    # music.delete()
    # prevent from killing
    os.remove(filename)
    return result


if __name__ == "__main__":
    app.run(debug=True)
