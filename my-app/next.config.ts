import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
  reactCompiler: true,
  images: {
    domains: ["images.indianexpress.com","www.technewsworld.com","cdn.beebom.com","www.facebook.com"],
    

  },
};

export default nextConfig;
