import React from 'react'
import Full_Specs from '@/app/Shared_Components/Full_Specs'
import Product_suggestions from '@/app/Shared_Components/product_suggestions'
export default function Full_specs_mobile({ full_specs }: { full_specs: any | null }) {
  return (
    <div className="flex flex-row w-full h-full gap-4 justify-center p-2 max-w-full items-top  ">
        {/* full specs section */}

        <div className="flex flex-2 w-full h-full gap-2 justify-center items-center p-2 pt-0 max-w-full  ">

            <Full_Specs full_specs={full_specs}/>
         
        </div>
        {/* mobile suggestions section */}
        <div className="flex flex-1 w-full h-full gap-2 justify-center items-center p-2  max-w-full  ">
            <Product_suggestions/>
        </div>
    </div>
  )
}
