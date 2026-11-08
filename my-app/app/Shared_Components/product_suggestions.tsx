import React from 'react'
import Samsung_S24_Ultra from '@/public/samimg.avif'
import Image from 'next/image'
function Product_suggestions() {
  return (
    <div className="flex flex-col border-2 rounded-[5px] border-gray-200  w-full h-full p-4 gap-4 bg-[#FFFFF]   ">
      <div className="flex flex-row justify-center items-center">
        <span className="text-[1.2em] font-medium">Explore Samsung Phones</span>
      </div>
      
      <div className="flex flex-row justify-around items-center gap-2 p-2 w-full border-[1.5px] border-blue-500 rounded-md justify-around items-center">
         <div className="flex flex-row justify-center items-center gap-2  w-full h-full hover:bg-gray-200 rounded-md p-1 box-border">
           <span className="text-[0.9em] truncate">Latest Phones</span>
         </div>
         <div className="flex flex-row justify-center items-center gap-2  w-full h-full hover:bg-gray-200 rounded-md p-1 box-border">
          <span className="text-[0.9em] truncate">Upcoming Phones</span>
         </div>
      </div>
      {/* Add a list of suggested products here */}
      <div className="flex flex-col gap-2  w-full">
        
         <div className="flex flex-row justify-start items-start gap-2 p-1 border rounded-[5px] border-gray-200 bg-white ">
            <div className="flex flex-row justify-center items-center gap-2  p-1">
              <Image src={Samsung_S24_Ultra} alt="Samsung S24 Ultra" width={50} height={50} className="rounded-[5px] object-cover " />
            </div>
            <div className="flex flex-col gap-2 justify-start items-start  w-full h-full ">
              <span>Samsung S24 Ultra</span>
              <span>$ 52,000</span>
            </div>
         </div>

      </div>

    </div>
  )
}

export default Product_suggestions