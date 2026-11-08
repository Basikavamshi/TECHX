
import React from 'react'
import { TiArrowSortedDown } from "react-icons/ti";
import Image from 'next/image';
import logo_pt from "@/public/logo_pt.jpg"
function YTvidoes() {
    const array=["prasad tech in telugu","fashion ferge","best tech videos","prasad tech in ","prasad tech in telugu","fashion ferge","best tech videos","prasad tech in "];
    return (
        <div className=' flex flex-col w-full h-full gap-4  justify-center p-2 max-w-full  '>
            <div className='flex flex-row gap-2 md:gap-16 items-center  justify-start w-max h-full '>
                <div className='flex flex-row justify-between items-center border-2 gap-1 sm2:gap-2 p-1 pt-1 pb-1 border-red-500 box-border rounded-[8px]'>
                    <span className='text-[1em] sm2:text-[0.9em] font-medium'>Telugu</span>
                    <TiArrowSortedDown className='size-4' />
                </div>
                <div className='flex flex-row justify-between items-center border-2 gap-1 sm2:gap-2 p-2 pt-1 pb-1 border-red-500 box-border rounded-[8px]'>
                    <span className='text-[1em] sm2:text-[0.9em] font-medium'>Review</span>
                    <TiArrowSortedDown className='size-4'/>
                </div>
            </div>
            {/* video section */}

            <div className="flex flex-row w-full h-full gap-2 justify-between  box-border  ">

                <div className="w-full  flex aspect-video flex-3   bg-gray-50 rounded-2xl  "
                   >
                    <iframe  className='w-full h-full rounded-2xl' 
                        src="https://www.youtube.com/embed/3GAj2FUq9ns?si=A04baPEb11uH_IgG&controls=0&modestbranding=1&rel=0" 
                        title="YouTube video player"  

                        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
                        allowFullScreen>
                    </iframe>
                </div>

                <div className="relative w-full h-[320px] flex-2 grid grid-rows-1 grid-cols-1 gap-1.5  justify-center  bg-[#142AEF] rounded-2xl  shadow-lg p-2 max-w-full  ">
                        <div className='absolute top-0 left-0 w-full h-full backdrop-blur-lg rounded-2xl bg-[#EDE5E5] opacity-80 z-2'></div>
                        <div className="flex flex-col w-full max-w-full  h-full overflow-y-auto scroll-smooth playlist-scroll gap-2   box-border">
                    
                            {
                            array.map((value,key)=>{
                                return(

                                <div className="grid grid-cols-[1fr_3fr] grid-row-1 justify-start items-center  p-4 pt-2 pb-2 w-full h-full  bg-[#EDEDED] border-white border-2  rounded-[12px] z-5 box-border " key={key}>
                                    <div className='grid grid-cols-1 grid-rows-1 aspect-square border-2 border-white w-[45px] h-[45px]  rounded-full overflow-hidden shrink-0'>
                                        <Image src={logo_pt} alt="logo" className="w-full h-full object-contain" />
                                    </div>
                                    <div className='grid grid-rows-[1fr_1fr] grid-cols-1 justify-start items-center  w-full h-full '>
                                        <span className='text-[1.2em] font-normal text-black truncate'>{value}</span>
                                        <span className='text-[1em] font-extralight text-grey'>5m followers</span>
                                    </div>
                                </div>

                                )
                            })
                                
                            }
                      </div>

                </div>

            </div>

        </div>
    )
}

export default YTvidoes