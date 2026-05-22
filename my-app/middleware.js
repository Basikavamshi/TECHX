import { NextResponse } from "next/server";
import { useStore } from "zustand";

export function middleware(request) {
    const token = request.cookies.get("access_token")?.value;
   

    if (request.nextUrl.pathname.startsWith("/login") && token) {
        return NextResponse.redirect(new URL("/", request.url));
    }
    if (request.nextUrl.pathname.startsWith("/signup") && token) {
        return NextResponse.redirect(new URL("/", request.url));
    }
    if (request.nextUrl.pathname.startsWith("/dashboard") && !token) {
        return NextResponse.redirect(new URL("/login", request.url));
    }
    if (request.nextUrl.pathname.startsWith("/Reset_Password") && token) {
        return NextResponse.redirect(new URL("/", request.url));
    }
    return NextResponse.next();

   
}
