import requests
import json
def emotion_detector(text_to_analyse):
    # URL of the  Emotion Predict service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    # Constructing the request payload in the expected format
    myobj = { "raw_document": { "text": text_to_analyse } }
    # Custom header specifying the model ID for the  Emotion Predict service
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    # Sending a POST request to the  Emotion Predict API
    response = requests.post(url, json=myobj, headers=header)
     # If the response status code is 200, extract the result from the response
    print("####### API RESPONSE:",response.status_code)
    result = {}
    if response.status_code == 200:
        # Parse the response from the API
        formatted_response = json.loads(response.text)
        result = formatted_response['emotionPredictions'][0]['emotion']
        result['dominant_emotion']=  max(result, key=result.get)
        # print("####### API RESULT:",result)
    # If the response status code is 500, set  result to None
    elif response.status_code == 400:
        result = {
            "anger": None, 
            "disgust": None, 
            "fear": None, 
            "joy": None, 
            "sadness": None, 
            "dominant_emotion":None
        }
    # For any other unexpected status codes, set result to None
    else:
        result = {
            "anger": None, 
            "disgust": None, 
            "fear": None, 
            "joy": None, 
            "sadness": None, 
            "dominant_emotion":None
        }
    # Return the result
    return result


