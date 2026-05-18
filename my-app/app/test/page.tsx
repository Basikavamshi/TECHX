"use client";

import useStore from "../store/store";
import { useState } from "react";
export default function TestPage() {
   const [name,setname]=useState("TechX");
   const count =
      useStore((state) => state.count);

   const inc =
      useStore((state) => state.setuser);


   return (

      <button onClick={() =>inc({ username: "John Doe", email: "john@example.com" })}>
         {count}
      </button>

   );
}