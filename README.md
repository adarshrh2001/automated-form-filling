
<h1> Automated_FormFilling_IBM </h1>

<h3>Abstract</h3>

India has a diverse linguistic heritage, and it has been frequently observed that monolingual individuals find it difficult to fill forms in banks or other governmental organizations as  most of the forms are in English. Additionally, the elderly and people with health conditions or impairments must rely on others to fill their forms/applications. It has also been noted that a large number of people, particularly farmers, self-employed women, people from the nation's backward classes, etc., are unaware of the wide range of government schemes or are unsure of the most suitable scheme for them. <br>
 Inorder to tackle this problem we have developed an interactive system “Dhvani” bot that communicates with the user in Kannada language, suggests the schemes that are suitable for them and also fills the form in English. The Dhvani voicebot is built using the RASA chatbot framework and uses NLU to comprehend the user utterance. RNN and SVM  are used to maintain conversation flow. A knowledge graph of government scheme related data is used to suggest the appropriate schemes to users. The proposed system  fills forms of government schemes automatically based on user input. It is developed for Kannada language which can be further extended for other languages in future

<h3>Requirements:</h3>

Rasa Version      :         2.8.12 <br>
Minimum Compatible Version: 2.8.9 <br>
Rasa SDK Version  :       2.8.5    <br>
Rasa X Version    :         None  <br>
Python Version    :        3.7.13 <br>
Operating System  :      Windows-10-10.0.22000-SP0 <br>
Flask                     :      2.1.0 <br>
tensorflow         :         2.6.3   <br>
Gremlinpython  :          3.6.1       <br>
gTTS                 :          2.2.4 <br>
matplotlib         :         3.3.4  <br>
numpy              :          1.19.5 <br>
pandas              :          1.3.5 <br>
pdfrw               :           0.4 <br>
playsound        :            1.3.0 <br>
pyglet              :           1.5.26 <br>
requests           :           2.28.1 <br>
scikit-learn       :           0.24.2 <br>
googletrans      :            4.0.0 <br>

Running the application after cloning:

<b>Step 1:</b> Run the gremlin server by double clicking on the batch file.
![11](https://user-images.githubusercontent.com/78919646/215789119-35dba0f6-84bd-4820-a5bf-e1a00f34d3c5.jpg)


<b>Step 2:</b> Run the rasa actions server in terminal 1

![112](https://user-images.githubusercontent.com/78919646/215789206-a3d2eccc-9d98-4931-b3fd-c33d157c5ade.jpg)

<b>Step 3:</b> Run the rasa server in terminal 2

![11112](https://user-images.githubusercontent.com/78919646/215789220-0167a5fb-bc6b-4819-ae11-a76f1c1f4bfe.jpg)

<b>Step 4:</b> Run the flask application in terminal 3
![1222](https://user-images.githubusercontent.com/78919646/215789163-608f3f65-502d-4ca3-b5f9-c3cd076f2b13.jpg)


<b>Step 5:</b> Open the localhost http://127.0.0.1:5000/ on your browser .

Once the scheme prediction and form filling is done , press the PDF button to download the filled form .

<h3>Output snapshots :</h3>

![d1](https://user-images.githubusercontent.com/78919646/215788976-cfee5832-6b40-47df-ab28-0dd59f36e631.jpg)

![d2](https://user-images.githubusercontent.com/78919646/215785140-32f1e187-47c7-47e3-af65-f5c67993e111.jpg)

![sww](https://user-images.githubusercontent.com/78919646/215785164-ea4dfcdf-a3b0-4045-94ff-00a66bb6cdb2.jpg)

![pdf](https://user-images.githubusercontent.com/78919646/215785178-282605fa-cc69-4398-8109-02c95f890af9.jpg)
