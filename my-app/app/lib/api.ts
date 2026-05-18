import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:8000', // Replace with your API base URL
    timeout: 10000, // Set a timeout for requests (optional)
    headers: {
        'Content-Type': 'application/json', // Set default headers (optional)
    },
    withCredentials: true, // Custom property to indicate that this instance should include auth tokens
});

export default api;