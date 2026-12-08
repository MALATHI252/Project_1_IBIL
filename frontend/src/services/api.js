import axios from 'axios';

const api = axios.create({
    baseURL: 'http://127.0.0.1:8000/api/'
});
api.interceptors.request.use(
    (config)=>{
        console.log("Sending API request");
         const accessToken = localStorage.getItem('access');
         if (accessToken) {
            config.headers.Authorization = `Bearer ${accessToken}`;
         }
         return config;
    },
    (error)=>{
        return Promise.reject(error);
    }
);
api.interceptors.response.use(
    (response)=>{
        console.log("API response received");
        return response;
    },
    (error)=>{
        if(!error.response){
            console.log("Server is not responding");
        }
        return Promise.reject(error);
    }
);

export default api;