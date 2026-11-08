import React from 'react'
import Image from 'next/image'
import img from '../../public/iphone.png'
import Header from '../Shared_Components/header'
function LatestMobiles() {
  return (
    <div className='flex flex-col w-dvw h-full gap-4 p-3 md2:p-4 md:p-8 box-border lg:max-w-5xl'>
        <div className='flex flex-row justify-between items-center w-full '>
            <Header title="Latest Mobiles" />

            <div className='flex justify-center items-center'>
                <button className='text-[0.9em]'>View All</button>
            </div>
        </div>
        <div className='flex flex-row justify-start items-start gap-4 w-full h-full overflow-scroll p-1 pt-0 '>
            <div className='relative flex flex-col w-full min-w-[150px] max-w-[200px] h-fit  gap-2'>
                <div className='relative w-full h-[170px]'>
                    <Image src="https://images.indianexpress.com/2026/01/Tech-featured-image55.jpg?w=1600" alt="Trending Image" fill className='w-full h-full object-cover border-2 border-amber-50 rounded-[0.6em]'/>
                    <div className='absolute flex justify-center items-center bottom-1.5 right-0 p-0.5 pl-1.5 pr-1 rounded-full rounded-r-none bg-white bg-opacity-80 box-border'>
                        <span className='text-blue-500 font-bold'>4.5/5</span>
                    </div>
                    
                </div>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>Samsung Galaxy S21</span>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>$799</span>
            </div>
            <div className='relative flex flex-col w-full min-w-[150px] max-w-[200px] h-fit  gap-2'>
                <div className='relative w-full h-[170px]'>
                    <Image src="https://images.indianexpress.com/2026/01/Tech-featured-image55.jpg?w=1600" alt="Trending Image" fill className='w-full h-full object-cover border-2 border-amber-50 rounded-[0.6em]'/>
                    <span>4.5/5</span>
                </div>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>Samsung Galaxy S21</span>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>$799</span>
            </div>
            <div className='relative flex flex-col w-full min-w-[150px] max-w-[200px] h-fit  gap-2'>
                <div className='relative w-full h-[170px]'>
                    <Image src={img} alt="Trending Image" fill className='w-full h-full object-cover bg-blue-50 border-2 border-amber-50 rounded-[0.6em]'/>
                    <span>4.5/5</span>
                </div>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>Samsung Galaxy S21</span>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>$799</span>
            </div>
            <div className='relative flex flex-col w-full min-w-[150px] max-w-[200px] h-fit  gap-2'>
                <div className='relative w-full h-[170px]'>
                    <Image src={img} alt="Trending Image" fill className='w-full h-full object-cover bg-blue-50 border-2 border-amber-50 rounded-[0.6em]'/>
                    <span>4.5/5</span>
                </div>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>Samsung Galaxy S21</span>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>$799</span>
            </div>
            
            <div className='relative flex flex-col w-full min-w-[150px] max-w-[200px] h-fit  gap-2'>
                <div className='relative w-full h-[170px]'>
                    <Image src="https://images.indianexpress.com/2026/01/Tech-featured-image55.jpg?w=1600" alt="Trending Image" fill className='w-full h-full object-cover border-2 border-amber-50 rounded-[0.6em]'/>
                    <span>4.5/5</span>
                </div>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>Samsung Galaxy S21</span>
                <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.1em]'>$799</span>
            </div>
           
        </div>
    </div>
  )
}

export default LatestMobiles