'use client'
import Link from "next/link";
import { useState } from "react";
import api from "../lib/axios_interceptor"
import useStore from "../store/store";
import { useRouter } from "next/navigation";
import { useEffect } from "react";
export default function LoginPage() {

  const setUser =
      useStore((state) => state.setuser);
    
  const user=useStore((state) => state.user) ;
  const router=useRouter();
  const [formData, setFormData] = useState({
    email: "",
    password: ""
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
    api.post("/login/", formData).then(response => {
      setUser(response.data.user);
      router.push("/")
    }).catch(error => {
      setError("Invalid email or password");
      console.log("Login error:", error);
    });
    
  };

  useEffect(() => {
    console.log(user);
  }, [user]);


  return (
    <main className="min-h-screen w-full bg-linear-to-b from-blue-50 to-gray-100 px-4 py-10">
      <section className="mx-auto flex w-full max-w-md flex-col gap-6 rounded-2xl border border-gray-200 bg-white p-6 shadow-sm">
        <div className="flex flex-col gap-1">
          <h1 className="text-2xl font-semibold text-gray-900">Login</h1>
          <p className="text-sm text-gray-600">Welcome back to TechX.</p>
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

          <div className="flex flex-col gap-1">
            <label htmlFor="password" className="text-sm font-medium text-gray-700">
              Password
            </label>
            <input
              id="password"
              type="password"
              placeholder="Enter your password"
              className="h-11 rounded-lg border border-gray-300 px-3 text-sm text-gray-900 outline-none transition focus:border-blue-500"
              value={formData.password}
              onChange={handleChange}
              name="password"
            />
          </div>

          <button
            type="submit"
            className="mt-2 h-11 rounded-lg bg-blue-600 text-sm font-medium text-white transition hover:bg-blue-700"
          >
            Login
          </button>
        </form>
        <div className="flex flex-col gap-2">
            <p className="text-center text-sm text-gray-600">
              Don't have an account?{" "}
              <Link href="/signup" className="font-medium text-blue-600 hover:text-blue-700">
                Sign up
              </Link>
            </p>
            <p className="text-center text-sm text-gray-600">
              OR
            </p>
            <p className="text-center text-sm text-gray-600">
              forgot password? {" "}
              <Link href="/login/forgot_password" className="font-medium text-blue-600 hover:text-blue-700">
                recover
              </Link>
            </p>
        </div>
        <p className="text-center text-sm text-red-600">
          {error}
        </p>
      
      </section>
    </main>
  );
}
