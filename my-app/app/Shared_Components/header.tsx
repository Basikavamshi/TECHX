import React from 'react'

function Header({title}:{title:string}) {
  return (
    <div className='flex flex-row items-center gap-1 sm2:gap-2'>
        <svg width="3" height="20" viewBox="0 0 3 33" fill="none" xmlns="http://www.w3.org/2000/svg">
            <line x1="1.5" y1="31.5" x2="1.5" y2="1.5" stroke="#FF1803" strokeWidth="3" strokeLinecap="square"/>
        </svg>
        <span className='text-[0.9em] sm2:text-[1em] md2:text-[1.3em] tracking-wide'>{title}</span>
    </div>
  )
}

export default Header