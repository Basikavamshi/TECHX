'use client';
import React from 'react'
import Image from '../Components/ProductImage'
import Specs from '../Components/Specs'
import Title from '../Components/Title'
import YTvidoes from '../../Shared_Components/YTvidoes'
import Header from '../../Shared_Components/header'
import Full_specs_mobile from '../Components/Full_specs_mobile'
import {useEffect} from 'react'
import {useParams} from 'next/navigation'
import { useState } from 'react'
import axios from 'axios'

interface MobileData {
  name: string | null;
  brand_name:string | null;
  img: string[] | null;
  description: string | null;
  price: number | null;
  specs: string[] | null;
  full_specs: Record<string, Record<string, string>>[] | null;
  available_variants:Record<string,Record<string,string>> | null ;
  
}

function page() {
  
  const params = useParams();
  const slug = params;
  const id = slug?.slug[0];
  const config_id = slug?.slug[1];
  const [mobileData,setmobileData] = useState<MobileData | null>(null);
  const [error,seterror]=useState(null);
  
  useEffect(() => {
    // Fetch product details using the productId
    console.log("Fetching product details for ID:", id, "and config ID:", config_id,"slug:",slug);
    axios.get(`http://127.0.0.1:8000/product-detail/`,{
      params: {
        product_id: id,
        configuration_id: config_id
      }
    }).then((response) => {
      console.log("result");
      console.log(response.data);
      setmobileData(response.data);
    }).catch((error) => {
      console.error("Error fetching product details:", error);
      seterror(error);
    });

  },[id, config_id]);
  
  const GetUpdatedData=(variant_id:Number,color_id:Number)=>{
      console.log("variant id",variant_id,"color id",color_id);
     
      axios.post("http://127.0.0.1:8000/product-detail/",{"variant_id":variant_id,"color_id":color_id,"product_id":id}).then((data)=>{
          console.log("updated data :")
          console.log(data);
      })
  }

  return (
    
<div className='flex justify-center bg-linear-to-b from-slate-50 via-gray-50 to-gray-0 w-full h-full p-4 min-w-[200px] overflow-scroll'>
  {
    <div className='flex flex-col max-w-4xl w-dvw h-full  gap-4 '>
       
        {/* title */}
        <div className='w-full h-full '>
            <Title name={mobileData?.name} description={mobileData?.description} />
        </div>
        {/* rating and launch date */}
        <div className='flex flex-row gap-1 justify-between p-2 pb-0 pt-0 md:pl-2'>
            <span className='text-[0.7em] sm2:text-[0.9em] md:text-[1em] lg:text-[1.1em] font-medium text-gray-600'>Rating | 4.5/5</span>
            <span className='text-[0.7em] sm2:text-[0.9em] md:text-[1em] lg:text-[1.1em] font-medium text-gray-600'>Launch Date:25/02/2026</span>
        </div>
        {/* main */}
        <div className='flex flex-col md:flex-row w-full h-full gap-4 '>
            {/* image */}
            <div className='flex flex-1 w-full h-full'>
                <Image img={mobileData?.img} available_variants={mobileData?.available_variants} GetUpdatedData={GetUpdatedData}/>
            </div>
            {/* specs */}
            <div className='flex flex-1 w-full h-full p-2'>
                <Specs specs={mobileData?.specs} />
            </div>
           

        </div>
         {/*yt videos*/}
        
        <div className='flex flex-col w-full h-full gap-4 max-w-full'>
            <Header title='Youtube Videos'/>
            <YTvidoes/>
        </div>
        {/*full specs and mobile suggesions*/}
        
        <div className='flex flex-col w-full h-full gap-4 max-w-full'>
            <Header title='Full Specifications'/>
            <Full_specs_mobile full_specs={mobileData?.full_specs} />
        </div>
   
    </div>
  }
</div>

)
}

export default page