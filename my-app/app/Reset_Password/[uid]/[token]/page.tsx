'use client'
import { useParams } from "next/navigation";
import { useState } from "react";
import api from "../../../lib/axios_interceptor"
import { useRouter } from "next/navigation";
export default function LoginPage() {
  const router=useRouter()
  const params=useParams()
  const uid=params.uid
  const token=params.token
    
  const [formData, setFormData] = useState({
    password: "",
    new_password: ""
  });
  
  const [error,setError]=useState("");


  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData({
      ...formData,
      [name]: value
    });
  };
  

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    api.post(`/reset-password/${uid}/${token}/`, formData).then(response => {
      router.push("/login")
      console.log("Password reset successful:", response.data);
    }).catch(error => {
      console.log("Reset password error:", error.response);
      setError(error.response.data.error || "An error occurred while resetting the password.");
      
    });
    
  };


  return (
    <main className="min-h-screen w-full bg-linear-to-b from-blue-50 to-gray-100 px-4 py-10">
      <section className="mx-auto flex w-full max-w-md flex-col gap-6 rounded-2xl border border-gray-200 bg-white p-6 shadow-sm">
        <div className="flex flex-col gap-1">
          <h1 className="text-2xl font-semibold text-gray-900">Reset Password</h1>
          <p className="text-sm text-gray-600">Enter your new password below.</p>
        </div>

        <form className="flex flex-col gap-4" onSubmit={handleSubmit}>
          <div className="flex flex-col gap-1">
            <label htmlFor="password" className="text-sm font-medium text-gray-700">
              Password
            </label>
            <input
              id="password"
              type="password"
              placeholder="Enter your New password"
              className="h-11 rounded-lg border border-gray-300 px-3 text-sm text-gray-900 outline-none transition focus:border-blue-500"
              value={formData.password}
              onChange={handleChange}
              name="password"
            />
          </div>

          <div className="flex flex-col gap-1">
            <label htmlFor="new_password" className="text-sm font-medium text-gray-700">
              Confirm Password
            </label>
            <input
              id="new_password"
              type="password"
              placeholder="Confirm your new password"
              className="h-11 rounded-lg border border-gray-300 px-3 text-sm text-gray-900 outline-none transition focus:border-blue-500"
              value={formData.new_password}
              onChange={handleChange}
              name="new_password"
            />
          </div>

          <button
            type="submit"
            className="mt-2 h-11 rounded-lg bg-blue-600 text-sm font-medium text-white transition hover:bg-blue-700"
          >
            Reset Password
          </button>
        </form>
        
        <p className="text-center text-sm text-red-600">
          {error}
        </p>
      
      </section>
    </main>
  );
}
