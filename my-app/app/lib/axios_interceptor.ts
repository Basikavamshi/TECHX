// lib/axiosInterceptor.js

import api from './api'
import useStore from '../store/store';
let isRefreshing = false;
let failedQueue:{resolve: Function, reject: Function}[] = [];

const processQueue = (error:any, token:any = null) => {
  failedQueue.forEach(prom => {
    if (error) prom.reject(error);
    else prom.resolve(token);
  });
  failedQueue = [];
};

api.interceptors.response.use(
  (response) => response,

  async (error) => {

    const originalRequest = error.config;

    if (
      error.response?.status === 401 &&
      !originalRequest._retry &&
      originalRequest.url !== "/login/" &&
      originalRequest.url !== "/signup/" &&
      originalRequest.url !== "/refresh/"
    ) {

      if (isRefreshing) {

        return new Promise((resolve, reject) => {
          failedQueue.push({ resolve, reject });
        }).then(() => api(originalRequest));

      }

      originalRequest._retry = true;
      isRefreshing = true;

      try {

        await api.post("/refresh/");

        processQueue(null);

        return api(originalRequest);

      } catch (err) {
        const logout = useStore.getState().logout;
        
        processQueue(err, null);

        logout();
        window.location.href = "/login";

        return Promise.reject(err);

      } finally {

        isRefreshing = false;

      }
    }

    return Promise.reject(error);
  }
);

export default api;