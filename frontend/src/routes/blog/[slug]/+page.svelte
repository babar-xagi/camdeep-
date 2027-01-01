<script lang="ts">
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { apiGet, mediaUrl } from '#lib/api';

	type PostDetail = {
		title: string;
		content: string;
		author: string;
		featured_image_url: string | null;
		recent_posts: { slug: string; title: string }[];
	};

	let post = $state<PostDetail | null>(null);
	let error = $state('');

	onMount(async () => {
		try {
			post = await apiGet<PostDetail>(`/blog/${page.params.slug}`);
		} catch (err) {
			error = err instanceof Error ? err.message : 'Post not found.';
		}
	});
</script>

<section class="page page-narrow">
	{#if error}
		<p class="text-red-700">{error}</p>
	{:else if !post}
		<p>Loading post...</p>
	{:else}
		{#if post.featured_image_url}
			<img src={mediaUrl(post.featured_image_url)} alt="" class="mb-8 h-72 w-full rounded-[1.8rem] object-cover shadow-lg" />
		{/if}
		<p class="eyebrow">Journal</p>
		<h1 class="mt-4 text-5xl">{post.title}</h1>
		<p class="mt-3 text-sm text-navy/55">By {post.author}</p>
		<div class="mt-8 whitespace-pre-line text-lg leading-8 text-navy/80">{post.content}</div>
	{/if}
</section>
