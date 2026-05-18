'use client'
import React from 'react'
import useStore from '../store/store'
import api from '../lib/api';
import { CircleUser } from 'lucide-react';
function Profile({OpenProfile}:{OpenProfile:boolean}) {
  const user=useStore((state) => state.user);
  const logout=()=>{
      api.post("/logout/").then(response => {
        useStore.getState().logout();
        
      });
  }
  return (
    <div className={`${OpenProfile?"absolute":"hidden"} top-10 right-0 border border-gray-200 rounded-md  bg-white shadow-2xs p-4 `}>
        <div className='flex flex-col justify-items-start'>
            <div className='flex flex-row justify-center align-middle items-center gap-2'>
                <div className='w-full h-full'>
                    <CircleUser className='size-8'/>
                </div>
                <div className='flex flex-col '>
                    <span className='text-[1.2em] text-nowrap font-medium'>{user?.username}</span>
                    <span className='text-[0.9em] text-nowrap font-light text-gray-500'>{user?.email}</span>
                </div>
            </div>
            <button className='bg-red-500 text-white w-full mt-2 h-6.5 text-[0.9em] text-center rounded-md' onClick={logout}>
                Logout
            </button>
        </div>
    </div>
  )
}

export default Profile