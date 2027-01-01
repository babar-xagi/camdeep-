<script lang="ts">
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { apiGet } from '#lib/api';

	type ResourceDetail = {
		title: string;
		description: string;
		resource_type_label: string;
		author: string | null;
		external_url: string | null;
		has_file: boolean;
		related_skills: { slug: string; name: string }[];
	};

	let resource = $state<ResourceDetail | null>(null);
	let error = $state('');

	onMount(async () => {
		try {
			resource = await apiGet<ResourceDetail>(`/resources/${page.params.slug}`);
		} catch (err) {
			error = err instanceof Error ? err.message : 'Resource not found.';
		}
	});
</script>

<section class="mx-auto max-w-3xl px-4 py-16">
	{#if error}
		<p class="text-red-700">{error}</p>
	{:else if !resource}
		<p>Loading resource...</p>
	{:else}
		<p class="text-sm font-semibold text-blue">{resource.resource_type_label}</p>
		<h1 class="mt-3 text-5xl">{resource.title}</h1>
		<p class="mt-4 text-lg text-navy/75">{resource.description}</p>
		{#if resource.author}<p class="mt-3 text-sm">By {resource.author}</p>{/if}
		{#if resource.external_url}
			<a class="mt-6 inline-block rounded-full bg-blue px-5 py-3 font-semibold text-white" href={resource.external_url} target="_blank" rel="noreferrer">Open resource</a>
		{/if}
		{#if resource.has_file}
			<a class="mt-6 inline-block rounded-full bg-navy px-5 py-3 font-semibold text-white" href={`http://127.0.0.1:8000/api/resources/${page.params.slug}/download`}>Download</a>
		{/if}
	{/if}
</section>
