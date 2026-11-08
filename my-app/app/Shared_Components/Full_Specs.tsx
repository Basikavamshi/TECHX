import React from 'react'
interface FullSpecs{
    full_specs:Record<string,Record<string,string>>[] | null;
}
function Full_Specs({full_specs}: {full_specs: FullSpecs['full_specs']}) {
  const array=["General","Display","Camera","Performance","Battery","Connectivity","Audio","Sensors","Software"]
  const specs=[["display","1080x2400"],["camera","48MP main, 12MP ultra-wide"],["performance","Snapdragon 8 Gen 2"],["battery","5000mAh"],["connectivity","5G, Wi-Fi 6E"],["audio","Stereo speakers"],["sensors","Fingerprint, proximity, ambient light"],["software","Android 13"]]
  console.log("full_specs",full_specs);
  return (
    <div className='flex flex-col w-full h-full gap-2 max-w-full  p-2 justify-start items-center '>
        {

            full_specs?.map((item: any,key: any) => {
                 
                const [title,value]=Object.entries(item)[0];
                
                return(
                <div key={key} className="flex flex-col border-2 bg-white w-full aspect-4/2 rounded-[10px] border-gray-200 p-4 pt-2 gap-2">
                   <div className=''>
                       <span className='text-[1.2em] font-medium tracking-wide'>{title}</span>
                       <div className="w-full h-[2px] bg-[linear-gradient(to_right,_#F20F72_15%,_#6D6FBB_100%,_#0FB3EE_100%)] mt-2 rounded-3xl"></div>
                   </div>
                   <div className='flex flex-col w-full h-full gap-2 '>

                    {
                        value.map((spec:Record<string,string>,index:number) =>{
                            const [itemKey,itemValue]=Object.entries(spec)[0];
                            return(

                            <div className="grid grid-cols-2 justify-between  items-center w-full h-full gap-8 " key={key}>
                                <span className="font-medium text-gray-600">{itemKey}</span>
                                <span className="w-full">{itemValue}</span>
                             </div>
                        )

                        })
                         
                    }
                     
                   </div>
                </div>
            )})
        }
        
    </div>
  )
}


export default Full_Specs