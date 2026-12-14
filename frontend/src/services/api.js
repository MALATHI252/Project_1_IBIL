
import axios from "axios";

const api = axios.create({
    baseURL: "http://localhost:8000/api/",
    withCredentials: true
});

// Shared refresh request
let refreshPromise = null;

// STEP 1: Attach access token
api.interceptors.request.use(
    (config) => {
        const accessToken = sessionStorage.getItem("access");

        if (
            accessToken &&
            !config.url?.includes("token/refresh/") &&
            !config.url?.includes("login/")
        ) {
            config.headers = config.headers || {};
            config.headers.Authorization = `Bearer ${accessToken}`;
        }

        return config;
    },
    (error) => Promise.reject(error)
);

// STEP 2: Automatically refresh expired access tokens
api.interceptors.response.use(
    (response) => response,

    async (error) => {
        const originalRequest = error.config;

        if (
            error.response?.status === 401 &&
            originalRequest &&
            !originalRequest._retry &&
            !originalRequest.url?.includes("token/refresh/") &&
            !originalRequest.url?.includes("login/") &&
            !originalRequest.url?.includes("logout/")
        ) {
            originalRequest._retry = true;

            try {
                // Start refresh only if one is not already running
                if (!refreshPromise) {
                    refreshPromise = api.post("token/refresh/")
                        .then((response) => {
                            const newAccessToken =
                                response.data.data.access;

                            sessionStorage.setItem(
                                "access",
                                newAccessToken
                            );

                            return newAccessToken;
                        })
                        .finally(() => {
                            refreshPromise = null;
                        });
                }

                // Wait for the existing refresh request
                const newAccessToken = await refreshPromise;

                originalRequest.headers =
                    originalRequest.headers || {};

                originalRequest.headers.Authorization =
                    `Bearer ${newAccessToken}`;

                return api(originalRequest);

            } catch (refreshError) {
                sessionStorage.removeItem("access");
                window.location.href = "/";

                return Promise.reject(refreshError);
            }
        }

        return Promise.reject(error);
    }
);

export default api;
