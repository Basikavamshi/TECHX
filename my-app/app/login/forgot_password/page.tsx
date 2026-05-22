'use client'
import { useState } from "react";
import api from "../../lib/axios_interceptor"
import useStore from "../../store/store";
import { useEffect } from "react";
export default function LoginPage() {
  
  const [formData, setFormData] = useState({
    email: "",
  });
  
  const [Response,SetResponse]=useState("");


  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData({
      ...formData,
      [name]: value
    });
  };
  

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    api.post("/forgot-password/", formData).then(response => {
      SetResponse(response.data.message);
    })
    
  };



  return (
    <main className="min-h-screen w-full bg-linear-to-b from-blue-50 to-gray-100 px-4 py-10">
      <section className="mx-auto flex w-full max-w-md flex-col gap-6 rounded-2xl border border-gray-200 bg-white p-6 shadow-sm">
        <div className="flex flex-col gap-1">
          <h1 className="text-2xl font-semibold text-gray-900">Account Recovery</h1>
          <p className="text-sm text-gray-600">Enter your email address and we'll send you a link to reset your password.</p>
        </div>

        <form className="flex flex-col gap-4" onSubmit={handleSubmit}>
          <div className="flex flex-col gap-1">
            <label htmlFor="email" className="text-sm font-medium text-gray-700">
              Email
            </label>
            <input
              id="email"
              type="email"
              placeholder="you@example.com"
              className="h-11 rounded-lg border border-gray-300 px-3 text-sm text-gray-900 outline-none transition focus:border-blue-500"
              value={formData.email}
              onChange={handleChange}
              name="email"
            />
          </div>

          <button
            type="submit"
            className="mt-2 h-11 rounded-lg bg-blue-600 text-sm font-medium text-white transition hover:bg-blue-700"
          >
            Send Reset Link
          </button>
        </form>
        
        <p className="text-center text-sm text-green-600">
          {Response}
        </p>
      
      </section>
    </main>
  );
}
